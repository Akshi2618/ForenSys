import jwt
import datetime
from functools import wraps
from flask import request, jsonify, session
from db import execute_query
from audit_service import log_audit

JWT_SECRET = "ForenSys_Secure_JWT_Secret_Key_2026_Hospital_Standard"
JWT_ALGORITHM = "HS256"

def get_user_permissions(role_id):
    """Fetches list of granular permission codes for a given RoleID"""
    if not role_id:
        return []
    rows = execute_query(
        """SELECT p.PermissionCode 
           FROM Permission p
           JOIN RolePermission rp ON p.PermissionID = rp.PermissionID
           WHERE rp.RoleID = %s""",
        (role_id,)
    )
    return [r["PermissionCode"] for r in rows]

def generate_jwt_token(user_id, username, user_role, role_id):
    """Generates a signed JWT token containing user identity and permission claims"""
    permissions = get_user_permissions(role_id)
    payload = {
        "userID": user_id,
        "username": username,
        "role": user_role,
        "roleID": role_id,
        "permissions": permissions,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24),
        "iat": datetime.datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def decode_jwt_token(token_str):
    """Decodes and validates a JWT token string"""
    try:
        payload = jwt.decode(token_str, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None

def get_current_user():
    """Extracts authenticated user from Authorization Bearer header or Session"""
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        decoded = decode_jwt_token(token)
        if decoded:
            return decoded

    # Fallback to session
    user_id = session.get("user_id")
    if user_id:
        role_id = session.get("role_id")
        permissions = session.get("permissions", [])
        return {
            "userID": user_id,
            "username": session.get("username", "user"),
            "role": session.get("user_role", "Guest"),
            "roleID": role_id,
            "permissions": permissions
        }
    return None

def require_permission(permission_code):
    """
    Decorator for Flask route endpoints.
    Verifies user JWT token and checks if user possesses the required permission.
    Returns HTTP 401 if unauthenticated, or HTTP 403 Forbidden if permission is missing.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user = get_current_user()
            if not user:
                return jsonify({"error": "Authentication required. Please log in."}), 401
            
            user_perms = user.get("permissions", [])
            user_role = user.get("role", "")

            # Check granular permission code
            if permission_code not in user_perms:
                # Log unauthorized access attempt
                log_audit(
                    action_type="ACCESS_DENIED",
                    module="RBAC",
                    details=f"Denied access to endpoint requiring '{permission_code}'",
                    user_id=user.get("userID"),
                    username=user.get("username"),
                    user_role=user_role
                )
                return jsonify({
                    "error": "You are not authorized to access this resource.",
                    "requiredPermission": permission_code
                }), 403

            return f(*args, **kwargs)
        return decorated_function
    return decorator
