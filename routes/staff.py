from flask import Blueprint, request, jsonify
from db import execute_query, execute_write
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

staff_bp = Blueprint("staff", __name__)

@staff_bp.get("/")
@require_permission("staff.read")
def list_staff():
    rows = execute_query("SELECT * FROM Staff WHERE IsActive = TRUE ORDER BY FullName")
    return jsonify(rows), 200

@staff_bp.get("/<int:staff_id>")
@require_permission("staff.read")
def get_staff(staff_id):
    row = execute_query("SELECT * FROM Staff WHERE StaffID = %s", (staff_id,), fetchone=True)
    if not row:
        return jsonify({"error": "Staff member not found."}), 404
    return jsonify(row), 200

@staff_bp.post("/")
@require_permission("staff.create")
def create_staff():
    u = get_current_user()
    d = request.get_json(force=True)
    if not d.get("fullName") or not d.get("role"):
        return jsonify({"error": "'fullName' and 'role' are required."}), 400

    new_id = execute_write(
        """INSERT INTO Staff (FullName, Role, SLMCRegNo, ContactNo, Email, Department)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (d["fullName"], d["role"], d.get("slmcRegNo"), d.get("contactNo"), d.get("email"), d.get("department")),
    )

    log_audit(
        action_type="CREATE",
        module="Staff",
        table_affected="Staff",
        record_id=new_id,
        details=f"Registered staff member '{d['fullName']}' as Role '{d['role']}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Staff member created.", "staffID": new_id}), 201

@staff_bp.put("/<int:staff_id>")
@require_permission("staff.update")
def update_staff(staff_id):
    u = get_current_user()
    d = request.get_json(force=True)
    execute_write(
        """UPDATE Staff
           SET FullName   = COALESCE(%s, FullName),
               Role       = COALESCE(%s, Role),
               SLMCRegNo  = COALESCE(%s, SLMCRegNo),
               ContactNo  = COALESCE(%s, ContactNo),
               Email      = COALESCE(%s, Email),
               Department = COALESCE(%s, Department)
           WHERE StaffID = %s""",
        (d.get("fullName"), d.get("role"), d.get("slmcRegNo"), d.get("contactNo"), d.get("email"), d.get("department"), staff_id),
    )

    log_audit(
        action_type="UPDATE",
        module="Staff",
        table_affected="Staff",
        record_id=staff_id,
        details=f"Updated profile for staff ID {staff_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Staff member updated."}), 200

@staff_bp.delete("/<int:staff_id>")
@require_permission("staff.delete")
def deactivate_staff(staff_id):
    u = get_current_user()
    execute_write("UPDATE Staff SET IsActive = FALSE WHERE StaffID = %s", (staff_id,))

    log_audit(
        action_type="DELETE",
        module="Staff",
        table_affected="Staff",
        record_id=staff_id,
        details=f"Deactivated staff account ID {staff_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Staff member deactivated."}), 200
