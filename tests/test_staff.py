from unittest.mock import patch

def test_list_staff(client, admin_headers, mock_permissions):
    fake_staff = [{"StaffID": 1, "FullName": "Dr. Smith", "Role": "JudicialMedicalOfficer"}]
    with patch("routes.staff.execute_query", return_value=fake_staff):
        res = client.get("/api/staff/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_get_staff_not_found(client, admin_headers, mock_permissions):
    with patch("routes.staff.execute_query", return_value=None):
        res = client.get("/api/staff/99", headers=admin_headers)
        assert res.status_code == 404
        assert "Staff member not found" in res.json["error"]

def test_get_staff_success(client, admin_headers, mock_permissions):
    fake_member = {"StaffID": 1, "FullName": "Dr. Smith"}
    with patch("routes.staff.execute_query", return_value=fake_member):
        res = client.get("/api/staff/1", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["FullName"] == "Dr. Smith"

def test_create_staff_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/staff/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "'fullName' and 'role' are required" in res.json["error"]

def test_create_staff_success(client, admin_headers, mock_permissions):
    payload = {
        "fullName": "Dr. Alan Grant",
        "role": "Pathologist",
        "email": "alan@forensys.org"
    }
    with patch("routes.staff.execute_write", return_value=12), patch("routes.staff.log_audit"):
        res = client.post("/api/staff/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["staffID"] == 12

def test_update_staff(client, admin_headers, mock_permissions):
    payload = {"department": "Forensic Medicine"}
    with patch("routes.staff.execute_write", return_value=1), patch("routes.staff.log_audit"):
        res = client.put("/api/staff/12", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Staff member updated."

def test_deactivate_staff(client, admin_headers, mock_permissions):
    with patch("routes.staff.execute_write", return_value=1), patch("routes.staff.log_audit"):
        res = client.delete("/api/staff/12", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Staff member deactivated."
