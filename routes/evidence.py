from flask import Blueprint, request, jsonify
from db import execute_query, execute_write, call_procedure
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

evidence_bp = Blueprint("evidence", __name__)

@evidence_bp.get("/")
@require_permission("evidence.read")
def list_evidence():
    rows = execute_query(
        "SELECT e.*, s.FullName AS CollectorName, cc.ReferenceNo FROM Evidence e "
        "LEFT JOIN Staff s ON e.CollectedBy = s.StaffID "
        "LEFT JOIN ClinicalCase cc ON e.CaseID = cc.CaseID "
        "ORDER BY e.DateCollected DESC"
    )
    return jsonify(rows), 200

@evidence_bp.get("/<int:evidence_id>")
@require_permission("evidence.read")
def get_evidence(evidence_id):
    item = execute_query("SELECT * FROM Evidence WHERE EvidenceID = %s", (evidence_id,), fetchone=True)
    custody_trail = execute_query("SELECT * FROM ChainOfCustody WHERE EvidenceID = %s ORDER BY TransferDateTime", (evidence_id,))
    return jsonify({"evidence": item, "custodyTrail": custody_trail}), 200

@evidence_bp.post("/")
@require_permission("evidence.create")
def add_evidence():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("caseID") is None or not d.get("evidenceType"):
        return jsonify({"error": "'caseID' and 'evidenceType' are required."}), 400

    try:
        case_id = int(d["caseID"])
    except (ValueError, TypeError):
        return jsonify({"error": "'caseID' must be a valid integer."}), 400

    new_id = execute_write(
        """INSERT INTO Evidence (CaseID, EvidenceType, Description, DateCollected, CollectedBy, StorageLocation)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (case_id, d.get("evidenceType"), d.get("description"), d.get("dateCollected"), d.get("collectedBy"), d.get("storageLocation")),
    )

    log_audit(
        action_type="CREATE",
        module="Evidence",
        table_affected="Evidence",
        record_id=new_id,
        details=f"Logged evidence item '{d.get('evidenceType')}' for case ID {case_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Evidence recorded.", "evidenceID": new_id}), 201

@evidence_bp.post("/<int:evidence_id>/transfer")
@require_permission("evidence.custody")
def transfer_custody(evidence_id):
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if not d.get("transferredBy") or not d.get("transferredTo") or not d.get("purpose"):
        return jsonify({"error": "'transferredBy', 'transferredTo', and 'purpose' are required."}), 400

    call_procedure(
        "sp_TransferEvidenceCustody",
        (evidence_id, d["transferredBy"], d["transferredTo"], d["purpose"], d.get("remarks", "")),
    )

    log_audit(
        action_type="UPDATE",
        module="Evidence",
        table_affected="ChainOfCustody",
        record_id=evidence_id,
        details=f"Transferred evidence ID {evidence_id} from '{d['transferredBy']}' to '{d['transferredTo']}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Custody transfer recorded."}), 201
