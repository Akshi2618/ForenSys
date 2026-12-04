from flask import Blueprint, request, jsonify
from db import execute_query, execute_write, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

cases_bp = Blueprint("cases", __name__)

@cases_bp.get("/")
@require_permission("case.read")
def list_cases():
    rows = execute_query(
        """SELECT cc.*, p.FullName AS PatientName, p.NIC,
                  ct.CaseTypeName, s.FullName AS ResponsibleStaff
           FROM ClinicalCase cc
           JOIN Patient  p  ON cc.PatientID  = p.PatientID
           JOIN CaseType ct ON cc.CaseTypeID = ct.CaseTypeID
           JOIN Staff    s  ON cc.StaffID    = s.StaffID
           ORDER BY cc.CaseID DESC"""
    )
    return jsonify(rows), 200

@cases_bp.get("/<int:case_id>")
@require_permission("case.read")
def get_case(case_id):
    row = execute_query(
        """SELECT cc.*, p.FullName AS PatientName, ct.CaseTypeName,
                  s.FullName AS ResponsibleStaff
           FROM ClinicalCase cc
           JOIN Patient  p  ON cc.PatientID  = p.PatientID
           JOIN CaseType ct ON cc.CaseTypeID = ct.CaseTypeID
           JOIN Staff    s  ON cc.StaffID    = s.StaffID
           WHERE cc.CaseID = %s""",
        (case_id,), fetchone=True,
    )
    if not row:
        return jsonify({"error": "Case not found."}), 404
    return jsonify(row), 200

@cases_bp.get("/<int:case_id>/history")
@require_permission("case.read")
def case_history(case_id):
    results = call_procedure("sp_GetCaseHistory", (case_id,))
    keys = ["caseDetails", "examinations", "mlefRecords", "laboratoryTests", "evidence", "courtReports"]
    data = {}
    for i, rs in enumerate(results):
        data[keys[i] if i < len(keys) else f"resultSet{i}"] = rs
    return jsonify(data), 200

@cases_bp.post("/")
@require_permission("case.create")
def register_case():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if not d.get("referenceNo") or d.get("patientID") is None or d.get("caseTypeID") is None or d.get("staffID") is None:
        return jsonify({"error": "'referenceNo', 'patientID', 'caseTypeID', and 'staffID' are required."}), 400

    try:
        patient_id = int(d["patientID"])
        case_type_id = int(d["caseTypeID"])
        staff_id = int(d["staffID"])
    except (ValueError, TypeError):
        return jsonify({"error": "'patientID', 'caseTypeID', and 'staffID' must be valid integers."}), 400

    results = call_procedure(
        "sp_RegisterCase",
        (
            d["referenceNo"], patient_id, case_type_id, staff_id,
            d.get("incidentDate"), d.get("incidentLocation"), d.get("description"),
            d.get("policeStation"), d.get("policeReferenceNo"),
        ),
    )
    new_case_id = results[0][0]["NewCaseID"] if (results and results[0]) else None

    log_audit(
        action_type="CREATE",
        module="ClinicalCases",
        table_affected="ClinicalCase",
        record_id=new_case_id,
        details=f"Registered clinical case '{d.get('referenceNo')}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Case registered.", "caseID": new_case_id}), 201

@cases_bp.put("/<int:case_id>/close")
@require_permission("case.update")
def close_case(case_id):
    u = get_current_user()
    call_procedure("sp_CloseCase", (case_id,))
    log_audit("UPDATE", "ClinicalCases", "ClinicalCase", case_id, f"Closed clinical case ID {case_id}", u.get("userID"), u.get("username"), u.get("role"))
    return jsonify({"message": f"Case {case_id} closed."}), 200

@cases_bp.put("/<int:case_id>")
@require_permission("case.update")
def update_case(case_id):
    u = get_current_user()
    d = request.get_json(force=True)
    execute_write(
        """UPDATE ClinicalCase
           SET Status = COALESCE(%s, Status),
               StaffID = COALESCE(%s, StaffID)
           WHERE CaseID = %s""",
        (d.get("status"), d.get("staffID"), case_id),
    )
    log_audit("UPDATE", "ClinicalCases", "ClinicalCase", case_id, f"Updated clinical case ID {case_id}", u.get("userID"), u.get("username"), u.get("role"))
    return jsonify({"message": "Case updated."}), 200
