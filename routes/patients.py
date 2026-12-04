from flask import Blueprint, request, jsonify
from db import execute_query, execute_write
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

patients_bp = Blueprint("patients", __name__)

@patients_bp.get("/")
@require_permission("patient.read")
def list_patients():
    rows = execute_query("SELECT * FROM Patient ORDER BY PatientID DESC")
    return jsonify(rows), 200

@patients_bp.get("/<int:patient_id>")
@require_permission("patient.read")
def get_patient(patient_id):
    row = execute_query("SELECT * FROM Patient WHERE PatientID = %s", (patient_id,), fetchone=True)
    if not row:
        return jsonify({"error": "Patient not found."}), 404
    return jsonify(row), 200

@patients_bp.post("/")
@require_permission("patient.create")
def create_patient():
    u = get_current_user()
    d = request.get_json(force=True)
    name = d.get("fullName", "").strip()
    if not name:
        return jsonify({"error": "Full name is required."}), 400

    new_id = execute_write(
        """INSERT INTO Patient (FullName, NIC, DOB, Gender, Address, ContactNo, BHTNo, PersonStatus, NextOfKinName, NextOfKinContact)
           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        (name, d.get("nic"), d.get("dob"), d.get("gender"), d.get("address"),
         d.get("contactNo"), d.get("bhtNo"), d.get("personStatus", "Alive"),
         d.get("nextOfKinName"), d.get("nextOfKinContact")),
    )

    log_audit(
        action_type="CREATE",
        module="Patients",
        table_affected="Patient",
        record_id=new_id,
        details=f"Registered new patient '{name}' (NIC: {d.get('nic', 'N/A')})",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Patient registered.", "patientID": new_id}), 201

@patients_bp.put("/<int:patient_id>")
@require_permission("patient.update")
def update_patient(patient_id):
    u = get_current_user()
    d = request.get_json(force=True)
    execute_write(
        """UPDATE Patient
           SET FullName = COALESCE(%s, FullName),
               Address  = COALESCE(%s, Address),
               ContactNo= COALESCE(%s, ContactNo),
               PersonStatus = COALESCE(%s, PersonStatus)
           WHERE PatientID = %s""",
        (d.get("fullName"), d.get("address"), d.get("contactNo"), d.get("personStatus"), patient_id),
    )

    log_audit(
        action_type="UPDATE",
        module="Patients",
        table_affected="Patient",
        record_id=patient_id,
        details=f"Updated patient record ID {patient_id}",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Patient updated."}), 200

@patients_bp.delete("/<int:patient_id>")
@require_permission("patient.delete")
def delete_patient(patient_id):
    u = get_current_user()
    execute_write("DELETE FROM Patient WHERE PatientID = %s", (patient_id,))
    log_audit("DELETE", "Patients", "Patient", patient_id, f"Deleted patient ID {patient_id}", u.get("userID"), u.get("username"), u.get("role"))
    return jsonify({"message": "Patient record deleted."}), 200
