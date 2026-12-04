import db
from flask import request

def log_audit(action_type, module, table_affected=None, record_id=None, details=None, user_id=None, username=None, user_role=None):
    """
    Logs critical system actions to the AuditLog table.
    Captures UserID, Username, UserRole, ActionType, Module, TableAffected, RecordID, Details, and IPAddress.
    """
    try:
        ip = request.remote_addr if request else "127.0.0.1"
        
        # If user info is not provided explicitly, extract from session or request if available
        sql = """
            INSERT INTO AuditLog (UserID, Username, UserRole, ActionType, Module, TableAffected, RecordID, Details, IPAddress)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        db.execute_write(sql, (user_id, username, user_role, action_type, module, table_affected, record_id, details, ip))
    except Exception as e:
        print(f"[Audit Log Error] Failed to record audit log: {e}")
