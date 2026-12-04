from flask import Blueprint, request, jsonify
from db import execute_query, execute_write, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

laboratory_bp = Blueprint("laboratory", __name__)

@laboratory_bp.get("/")
@require_permission("laboratory.read")
def list_tests():
    rows = execute_query("SELECT lt.*, cc.ReferenceNo FROM LaboratoryTest lt JOIN ClinicalCase cc ON lt.CaseID = cc.CaseID ORDER BY lt.DateRequested DESC LIMIT 100")
    return jsonify(rows), 200

@laboratory_bp.get("/pending")
@require_permission("laboratory.read")
def pending_tests():
    rows = execute_query("SELECT * FROM vw_PendingLabTests ORDER BY DateRequested")
    return jsonify(rows), 200

@laboratory_bp.post("/")
@require_permission("laboratory.create")
def add_test():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("caseID") is None or not d.get("testType"):
        return jsonify({"error": "'caseID' and 'testType' are required."}), 400

    try:
        case_id = int(d["caseID"])
    except (ValueError, TypeError):
        return jsonify({"error": "'caseID' must be a valid integer."}), 400

    call_procedure("sp_AddLaboratoryTest", (case_id, d["testType"], d.get("sampleType"), d.get("laboratory")))

    log_audit(
        action_type="CREATE",
        module="Laboratory",
        table_affected="LaboratoryTest",
        details=f"Requested lab test '{d['testType']}' for case ID {case_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Lab test requested."}), 201

@laboratory_bp.put("/<int:test_id>/result")
@require_permission("laboratory.update")
def record_result(test_id):
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if not d.get("result"):
        return jsonify({"error": "'result' field is required."}), 400

    execute_write("UPDATE LaboratoryTest SET Result = %s, DateReceived = CURDATE() WHERE TestID = %s", (d["result"], test_id))

    log_audit(
        action_type="UPDATE",
        module="Laboratory",
        table_affected="LaboratoryTest",
        record_id=test_id,
        details=f"Recorded lab test result for test ID {test_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Lab result recorded."}), 200
