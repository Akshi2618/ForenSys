from unittest.mock import patch

def test_list_pm_cases(client, admin_headers, mock_permissions):
    fake_pm = [{"PMCaseID": 1, "InquestNo": "INQ-2026-001"}]
    with patch("routes.postmortem.execute_query", return_value=fake_pm):
        res = client.get("/api/postmortem/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_get_pm_case_not_found(client, admin_headers, mock_permissions):
    with patch("routes.postmortem.execute_query", return_value=None):
        res = client.get("/api/postmortem/99", headers=admin_headers)
        assert res.status_code == 404
        assert "Postmortem case not found" in res.json["error"]

def test_get_pm_case_success(client, admin_headers, mock_permissions):
    fake_case = {"PMCaseID": 1, "InquestNo": "INQ-2026-001"}
    with patch("routes.postmortem.execute_query", return_value=fake_case):
        res = client.get("/api/postmortem/1", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["InquestNo"] == "INQ-2026-001"

def test_register_pm_case_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/postmortem/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_register_pm_case_success(client, admin_headers, mock_permissions):
    payload = {
        "patientID": 1,
        "staffID": 2,
        "inquestNo": "INQ-2026-002",
        "dateOfInquest": "2026-07-24",
        "typeOfDeath": "Homicide"
    }
    fake_proc = [[{"NewPMCaseID": 5}]]
    with patch("routes.postmortem.call_procedure", return_value=fake_proc), \
         patch("routes.postmortem.log_audit"):
        res = client.post("/api/postmortem/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["pmCaseID"] == 5

def test_create_pm_record(client, admin_headers, mock_permissions):
    payload = {
        "staffID": 2,
        "causeOfDeath_Ia": "Blunt force trauma",
        "mannerOfDeath": "Unnatural",
        "status": "Draft"
    }
    with patch("routes.postmortem.execute_write", return_value=12), \
         patch("routes.postmortem.log_audit"):
        res = client.post("/api/postmortem/5/record", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["pmRecordID"] == 12

def test_update_pm_record(client, admin_headers, mock_permissions):
    payload = {"status": "Finalized"}
    with patch("routes.postmortem.execute_write", return_value=1), \
         patch("routes.postmortem.log_audit"):
        res = client.put("/api/postmortem/5/record", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "PM record updated."
