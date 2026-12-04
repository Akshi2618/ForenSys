from flask import Blueprint, request, jsonify, Response
from db import execute_query
from auth_middleware import require_permission
import csv
import io

audit_bp = Blueprint("audit", __name__)

@audit_bp.get("/")
@require_permission("audit.read")
def get_audit_logs():
    module = request.args.get("module")
    user_role = request.args.get("userRole")
    action_type = request.args.get("actionType")

    sql = "SELECT * FROM AuditLog WHERE 1=1"
    params = []

    if module:
        sql += " AND Module = %s"
        params.append(module)
    if user_role:
        sql += " AND UserRole = %s"
        params.append(user_role)
    if action_type:
        sql += " AND ActionType = %s"
        params.append(action_type)

    sql += " ORDER BY ActionDateTime DESC LIMIT 200"

    rows = execute_query(sql, tuple(params) if params else None)
    return jsonify(rows), 200

@audit_bp.get("/export")
@require_permission("audit.export")
def export_audit_logs():
    rows = execute_query("SELECT AuditID, ActionDateTime, UserID, Username, UserRole, ActionType, Module, TableAffected, RecordID, Details, IPAddress FROM AuditLog ORDER BY ActionDateTime DESC LIMIT 1000")
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["AuditID", "Timestamp", "UserID", "Username", "UserRole", "ActionType", "Module", "TableAffected", "RecordID", "Details", "IPAddress"])
    
    for r in rows:
        writer.writerow([
            r.get("AuditID"),
            str(r.get("ActionDateTime")),
            r.get("UserID"),
            r.get("Username"),
            r.get("UserRole"),
            r.get("ActionType"),
            r.get("Module"),
            r.get("TableAffected"),
            r.get("RecordID"),
            r.get("Details"),
            r.get("IPAddress")
        ])
    
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=ForenSys_AuditLog_Export.csv"}
    )
