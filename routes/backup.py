from flask import Blueprint, jsonify, send_from_directory, request
import os
import backup_service
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

backup_bp = Blueprint("backup", __name__)

@backup_bp.get("/")
@require_permission("backup.manage")
def get_backups():
    """Lists all available SQL database backups"""
    try:
        backups = backup_service.list_backups()
        return jsonify(backups), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@backup_bp.post("/create")
@require_permission("backup.manage")
def create_backup():
    """Triggers immediate automated backup of ForenSys_db"""
    u = get_current_user()
    try:
        res = backup_service.create_database_backup()
        log_audit(
            action_type="BACKUP_CREATE",
            module="Backup",
            details=f"Created database backup file '{res.get('filename')}' ({res.get('fileSize')})",
            user_id=u.get("userID"),
            username=u.get("username"),
            user_role=u.get("role")
        )
        return jsonify({
            "message": "Database backup created successfully!",
            "backup": res
        }), 201
    except Exception as e:
        return jsonify({"error": f"Backup failed: {str(e)}"}), 500

@backup_bp.get("/download/<filename>")
@require_permission("backup.manage")
def download_backup(filename):
    """Downloads specific backup SQL dump file"""
    safe_filename = os.path.basename(filename)
    try:
        return send_from_directory(backup_service.BACKUP_DIR, safe_filename, as_attachment=True)
    except Exception as e:
        return jsonify({"error": f"File not found: {str(e)}"}), 404

@backup_bp.post("/restore/<filename>")
@require_permission("backup.manage")
def restore_backup(filename):
    """Restores database state from chosen SQL backup dump"""
    safe_filename = os.path.basename(filename)
    u = get_current_user()
    try:
        count = backup_service.restore_database_backup(safe_filename)
        log_audit(
            action_type="BACKUP_RESTORE",
            module="Backup",
            details=f"Restored database state from backup file '{safe_filename}'",
            user_id=u.get("userID"),
            username=u.get("username"),
            user_role=u.get("role")
        )
        return jsonify({
            "message": f"Database restored successfully from {safe_filename}!",
            "statementsExecuted": count
        }), 200
    except Exception as e:
        return jsonify({"error": f"Restore failed: {str(e)}"}), 500
