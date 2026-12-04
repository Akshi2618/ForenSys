from flask import Blueprint, request, jsonify
from db import execute_query, execute_write
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

documents_bp = Blueprint("documents", __name__)

@documents_bp.get("/")
@require_permission("document.read")
def list_documents():
    case_id = request.args.get("caseID")
    pm_case_id = request.args.get("pmCaseID")

    if case_id:
        try:
            c_id = int(case_id)
        except ValueError:
            return jsonify({"error": "Invalid caseID parameter."}), 400
        rows = execute_query("SELECT * FROM Document WHERE CaseID = %s", (c_id,))
    elif pm_case_id:
        try:
            pm_id = int(pm_case_id)
        except ValueError:
            return jsonify({"error": "Invalid pmCaseID parameter."}), 400
        rows = execute_query("SELECT * FROM Document WHERE PMCaseID = %s", (pm_id,))
    else:
        rows = execute_query("SELECT * FROM Document ORDER BY UploadedDate DESC LIMIT 100")
    return jsonify(rows), 200

@documents_bp.post("/")
@require_permission("document.create")
def register_document():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if not d.get("fileName") or not d.get("filePath"):
        return jsonify({"error": "'fileName' and 'filePath' are required."}), 400

    new_id = execute_write(
        """INSERT INTO Document (CaseID, PMCaseID, DocumentType, FileName, FilePath, UploadedBy)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (d.get("caseID"), d.get("pmCaseID"), d.get("documentType"), d["fileName"], d["filePath"], d.get("uploadedBy")),
    )
    log_audit("CREATE", "Documents", "Document", new_id, f"Uploaded document '{d['fileName']}'", u.get("userID") if u else None, u.get("username") if u else None, u.get("role") if u else None)
    return jsonify({"message": "Document registered.", "documentID": new_id}), 201

