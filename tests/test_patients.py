from unittest.mock import patch

def test_list_patients(client, admin_headers, mock_permissions):
    fake_patients = [{"PatientID": 1, "FullName": "Jane Doe", "NIC": "123456789V"}]
    with patch("routes.patients.execute_query", return_value=fake_patients):
        res = client.get("/api/patients/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1
        assert res.json[0]["FullName"] == "Jane Doe"

def test_get_patient_not_found(client, admin_headers, mock_permissions):
    with patch("routes.patients.execute_query", return_value=None):
        res = client.get("/api/patients/99", headers=admin_headers)
        assert res.status_code == 404
        assert "Patient not found" in res.json["error"]

def test_get_patient_success(client, admin_headers, mock_permissions):
    fake_patient = {"PatientID": 1, "FullName": "Jane Doe"}
    with patch("routes.patients.execute_query", return_value=fake_patient):
        res = client.get("/api/patients/1", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["PatientID"] == 1

def test_create_patient_missing_name(client, admin_headers, mock_permissions):
    res = client.post("/api/patients/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "Full name is required" in res.json["error"]

def test_create_patient_success(client, admin_headers, mock_permissions):
    payload = {
        "fullName": "Jane Doe",
        "nic": "987654321V",
        "gender": "Female",
        "contactNo": "0771234567"
    }
    with patch("routes.patients.execute_write", return_value=50), \
         patch("routes.patients.log_audit"):
        res = client.post("/api/patients/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["patientID"] == 50

def test_update_patient(client, admin_headers, mock_permissions):
    payload = {"fullName": "Jane Smith"}
    with patch("routes.patients.execute_write", return_value=1), \
         patch("routes.patients.log_audit"):
        res = client.put("/api/patients/50", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Patient updated."

def test_delete_patient(client, admin_headers, mock_permissions):
    with patch("routes.patients.execute_write", return_value=1), \
         patch("routes.patients.log_audit"):
        res = client.delete("/api/patients/50", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Patient record deleted."
