from flask import Blueprint, request, jsonify, session
from db import execute_query, execute_write
import hashlib
from auth_middleware import generate_jwt_token, get_user_permissions
from audit_service import log_audit

auth_bp = Blueprint("auth", __name__)

ROLE_DASHBOARDS = {
    "Admin":                  "/admin/dashboard",
    "JudicialMedicalOfficer": "/jmo/dashboard",
    "Pathologist":            "/pathologist/dashboard",
    "Nurse":                  "/nurse/dashboard",
    "EvidenceOfficer":        "/evidence/dashboard",
    "LabTechnician":          "/laboratory/dashboard",
    "Clerk":                  "/clerk/dashboard",
}

def _hash_password(plain: str) -> str:
    return hashlib.sha256(plain.encode()).hexdigest()

@auth_bp.post("/login")
def login():
    data = request.get_json(force=True)
    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"error": "Username and password required."}), 400

    user = execute_query(
        "SELECT * FROM User WHERE Username = %s AND IsActive = TRUE",
        (username,), fetchone=True
    )

    if not user or user["PasswordHash"] != _hash_password(password):
        log_audit("LOGIN_FAILED", "Authentication", "User", None, f"Failed login attempt for username '{username}'")
        return jsonify({"error": "Invalid credentials."}), 401

    role_id = user.get("RoleID") or 1
    permissions = get_user_permissions(role_id)
    token = generate_jwt_token(user["UserID"], user["Username"], user["UserRole"], role_id)

    execute_write("UPDATE User SET LastLogin = NOW() WHERE UserID = %s", (user["UserID"],))

    session["user_id"] = user["UserID"]
    session["username"] = user["Username"]
    session["user_role"] = user["UserRole"]
    session["role_id"] = role_id
    session["permissions"] = permissions

    log_audit(
        action_type="LOGIN_SUCCESS",
        module="Authentication",
        table_affected="User",
        record_id=user["UserID"],
        details=f"User '{user['Username']}' logged in successfully as {user['UserRole']}",
        user_id=user["UserID"],
        username=user["Username"],
        user_role=user["UserRole"]
    )

    dashboard_path = ROLE_DASHBOARDS.get(user["UserRole"], "/dashboard.html")

    return jsonify({
        "message": "Login successful.",
        "token": token,
        "userID": user["UserID"],
        "username": user["Username"],
        "role": user["UserRole"],
        "roleID": role_id,
        "permissions": permissions,
        "dashboardPath": dashboard_path
    }), 200

@auth_bp.post("/logout")
def logout():
    user_id = session.get("user_id")
    username = session.get("username")
    user_role = session.get("user_role")
    if user_id:
        log_audit("LOGOUT", "Authentication", "User", user_id, f"User '{username}' logged out", user_id, username, user_role)
    session.clear()
    return jsonify({"message": "Logged out."}), 200
