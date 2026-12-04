from flask import Blueprint, request, jsonify
from db import execute_query, execute_write, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

postmortem_bp = Blueprint("postmortem", __name__)

@postmortem_bp.get("/")
@require_permission("postmortem.read")
def list_pm_cases():
    rows = execute_query("SELECT * FROM vw_PostmortemSummary ORDER BY DateOfInquest DESC")
    return jsonify(rows), 200

@postmortem_bp.get("/<int:pm_case_id>")
@require_permission("postmortem.read")
def get_pm_case(pm_case_id):
    row = execute_query("SELECT * FROM vw_PostmortemSummary WHERE PMCaseID = %s", (pm_case_id,), fetchone=True)
    if not row:
        return jsonify({"error": "Postmortem case not found."}), 404
    return jsonify(row), 200

@postmortem_bp.post("/")
@require_permission("postmortem.create")
def register_pm_case():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("patientID") is None or d.get("staffID") is None or not d.get("inquestNo") or not d.get("dateOfInquest") or not d.get("typeOfDeath"):
        return jsonify({"error": "'patientID', 'staffID', 'inquestNo', 'dateOfInquest', and 'typeOfDeath' are required."}), 400

    try:
        patient_id = int(d["patientID"])
        staff_id = int(d["staffID"])
    except (ValueError, TypeError):
        return jsonify({"error": "'patientID' and 'staffID' must be valid integers."}), 400

    results = call_procedure(
        "sp_RegisterPostmortemCase",
        (patient_id, staff_id, d["inquestNo"], d["dateOfInquest"], d["typeOfDeath"]),
    )
    new_id = results[0][0]["NewPMCaseID"] if (results and results[0]) else None

    log_audit(
        action_type="CREATE",
        module="Postmortem",
        table_affected="PostmortemCase",
        record_id=new_id,
        details=f"Registered postmortem autopsy case '{d['inquestNo']}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "PM Case registered.", "pmCaseID": new_id}), 201

@postmortem_bp.post("/<int:pm_case_id>/record")
@require_permission("postmortem.update")
def create_pm_record(pm_case_id):
    u = get_current_user()
    d = request.get_json(force=True)
    new_id = execute_write(
        """INSERT INTO PMRecord
               (PMCaseID, StaffID, ExternalFindings, InternalFindings, CauseOfDeath_Ia, CauseOfDeath_Ib, CauseOfDeath_Ic, CauseOfDeath_II, MannerOfDeath, Verdict, ReportDate, Status)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        (
            pm_case_id, d.get("staffID"), d.get("externalFindings"), d.get("internalFindings"),
            d.get("causeOfDeath_Ia"), d.get("causeOfDeath_Ib"), d.get("causeOfDeath_Ic"),
            d.get("causeOfDeath_II"), d.get("mannerOfDeath"), d.get("verdict"),
            d.get("reportDate"), d.get("status", "Draft"),
        ),
    )

    log_audit(
        action_type="CREATE",
        module="Postmortem",
        table_affected="PMRecord",
        record_id=new_id,
        details=f"Recorded autopsy findings & Cause of Death for PM Case ID {pm_case_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "PM record created.", "pmRecordID": new_id}), 201

@postmortem_bp.put("/<int:pm_case_id>/record")
@require_permission("postmortem.update")
def update_pm_record(pm_case_id):
    u = get_current_user()
    d = request.get_json(force=True)
    execute_write(
        """UPDATE PMRecord
           SET ExternalFindings = COALESCE(%s, ExternalFindings),
               InternalFindings = COALESCE(%s, InternalFindings),
               CauseOfDeath_Ia  = COALESCE(%s, CauseOfDeath_Ia),
               CauseOfDeath_Ib  = COALESCE(%s, CauseOfDeath_Ib),
               CauseOfDeath_Ic  = COALESCE(%s, CauseOfDeath_Ic),
               CauseOfDeath_II  = COALESCE(%s, CauseOfDeath_II),
               MannerOfDeath    = COALESCE(%s, MannerOfDeath),
               Verdict          = COALESCE(%s, Verdict),
               Status           = COALESCE(%s, Status)
           WHERE PMCaseID = %s""",
        (
            d.get("externalFindings"), d.get("internalFindings"),
            d.get("causeOfDeath_Ia"), d.get("causeOfDeath_Ib"),
            d.get("causeOfDeath_Ic"), d.get("causeOfDeath_II"),
            d.get("mannerOfDeath"), d.get("verdict"), d.get("status"), pm_case_id,
        ),
    )

    log_audit(
        action_type="UPDATE",
        module="Postmortem",
        table_affected="PMRecord",
        record_id=pm_case_id,
        details=f"Updated autopsy findings for PM Case ID {pm_case_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "PM record updated."}), 200
