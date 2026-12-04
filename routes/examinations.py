from flask import Blueprint, request, jsonify
from db import execute_query, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

examinations_bp = Blueprint("examinations", __name__)

@examinations_bp.get("/")
@require_permission("examination.read")
def list_examinations():
    case_id = request.args.get("caseID")
    if not case_id:
        rows = execute_query(
            """SELECT e.*, s.FullName AS ExaminerName, cc.ReferenceNo
               FROM Examination e
               JOIN Staff s ON e.StaffID = s.StaffID
               JOIN ClinicalCase cc ON e.CaseID = cc.CaseID
               ORDER BY e.ExaminationDate DESC LIMIT 100"""
        )
        return jsonify(rows), 200

    rows = execute_query(
        """SELECT e.*, s.FullName AS ExaminerName
           FROM Examination e
           JOIN Staff s ON e.StaffID = s.StaffID
           WHERE e.CaseID = %s ORDER BY e.ExaminationDate""",
        (int(case_id),),
    )
    return jsonify(rows), 200

@examinations_bp.post("/")
@require_permission("examination.create")
def add_examination():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("caseID") is None or d.get("staffID") is None:
        return jsonify({"error": "'caseID' and 'staffID' are required."}), 400

    try:
        case_id = int(d["caseID"])
        staff_id = int(d["staffID"])
    except (ValueError, TypeError):
        return jsonify({"error": "'caseID' and 'staffID' must be valid integers."}), 400

    results = call_procedure(
        "sp_AddExamination",
        (case_id, staff_id, d.get("examinationType"), d.get("findings")),
    )
    new_id = results[0][0]["NewExaminationID"] if (results and results[0]) else None

    log_audit(
        action_type="CREATE",
        module="Examinations",
        table_affected="Examination",
        record_id=new_id,
        details=f"Recorded examination for case ID {case_id} ({d.get('examinationType')})",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Examination recorded.", "examinationID": new_id}), 201
