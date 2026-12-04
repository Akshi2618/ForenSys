from unittest.mock import patch

def test_list_cases_unauthenticated(client):
    res = client.get("/api/cases/")
    assert res.status_code == 401

def test_list_cases_success(client, admin_headers, mock_permissions):
    fake_cases = [{"CaseID": 1, "ReferenceNo": "REF001", "PatientName": "John Doe"}]
    with patch("routes.cases.execute_query", return_value=fake_cases):
        res = client.get("/api/cases/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1
        assert res.json[0]["ReferenceNo"] == "REF001"

def test_get_case_not_found(client, admin_headers, mock_permissions):
    with patch("routes.cases.execute_query", return_value=None):
        res = client.get("/api/cases/999", headers=admin_headers)
        assert res.status_code == 404
        assert "Case not found" in res.json["error"]

def test_get_case_success(client, admin_headers, mock_permissions):
    fake_case = {"CaseID": 1, "ReferenceNo": "REF001", "PatientName": "John Doe"}
    with patch("routes.cases.execute_query", return_value=fake_case):
        res = client.get("/api/cases/1", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["CaseID"] == 1

def test_case_history(client, admin_headers, mock_permissions):
    fake_results = [[{"CaseID": 1}], [{"ExamID": 10}]]
    with patch("routes.cases.call_procedure", return_value=fake_results):
        res = client.get("/api/cases/1/history", headers=admin_headers)
        assert res.status_code == 200
        assert "caseDetails" in res.json
        assert "examinations" in res.json

def test_register_case_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/cases/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_register_case_invalid_integer(client, admin_headers, mock_permissions):
    payload = {"referenceNo": "REF002", "patientID": "invalid", "caseTypeID": 1, "staffID": 1}
    res = client.post("/api/cases/", json=payload, headers=admin_headers)
    assert res.status_code == 400
    assert "must be valid integers" in res.json["error"]

def test_register_case_success(client, admin_headers, mock_permissions):
    payload = {
        "referenceNo": "REF002",
        "patientID": 1,
        "caseTypeID": 2,
        "staffID": 3,
        "description": "Test case description"
    }
    fake_proc_result = [[{"NewCaseID": 101}]]
    with patch("routes.cases.call_procedure", return_value=fake_proc_result), \
         patch("routes.cases.log_audit"):
        res = client.post("/api/cases/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["message"] == "Case registered."
        assert res.json["caseID"] == 101

def test_close_case(client, admin_headers, mock_permissions):
    with patch("routes.cases.call_procedure"), patch("routes.cases.log_audit"):
        res = client.put("/api/cases/1/close", headers=admin_headers)
        assert res.status_code == 200
        assert "closed" in res.json["message"]

def test_update_case(client, admin_headers, mock_permissions):
    payload = {"status": "Closed", "staffID": 2}
    with patch("routes.cases.execute_write", return_value=1), patch("routes.cases.log_audit"):
        res = client.put("/api/cases/1", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Case updated."
