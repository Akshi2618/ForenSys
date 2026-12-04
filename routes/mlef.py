from flask import Blueprint, request, jsonify
from db import execute_query, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

mlef_bp = Blueprint("mlef", __name__)

@mlef_bp.get("/")
@require_permission("mlef.read")
def list_mlef():
    rows = execute_query("SELECT * FROM vw_MLEFHistory ORDER BY IssuedDate DESC LIMIT 100")
    return jsonify(rows), 200

@mlef_bp.post("/")
@require_permission("mlef.create")
def issue_mlef():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("caseID") is None or not d.get("mlefNumber") or d.get("issuedBy") is None:
        return jsonify({"error": "'caseID', 'mlefNumber', and 'issuedBy' are required."}), 400

    try:
        case_id = int(d["caseID"])
        issued_by = int(d["issuedBy"])
        exam_id = int(d["examinationID"]) if d.get("examinationID") is not None else None
    except (ValueError, TypeError):
        return jsonify({"error": "'caseID', 'issuedBy', and 'examinationID' must be valid integers."}), 400

    call_procedure(
        "sp_IssueMLEF",
        (
            case_id, exam_id, d["mlefNumber"],
            issued_by, d.get("natureOfHarm"), d.get("categoryOfHurt"),
        ),
    )

    log_audit(
        action_type="CREATE",
        module="MLEF",
        table_affected="MLEFRecord",
        details=f"Issued MLEF record '{d.get('mlefNumber')}' for case ID {case_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "MLEF issued successfully."}), 201
