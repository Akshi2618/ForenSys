from unittest.mock import patch

def test_list_tests(client, admin_headers, mock_permissions):
    fake_tests = [{"TestID": 1, "TestType": "Toxicology"}]
    with patch("routes.laboratory.execute_query", return_value=fake_tests):
        res = client.get("/api/laboratory/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_pending_tests(client, admin_headers, mock_permissions):
    fake_pending = [{"TestID": 2, "TestType": "Histopathology"}]
    with patch("routes.laboratory.execute_query", return_value=fake_pending):
        res = client.get("/api/laboratory/pending", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_add_test_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/laboratory/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_add_test_invalid_case_id(client, admin_headers, mock_permissions):
    res = client.post("/api/laboratory/", json={"caseID": "xyz", "testType": "DNA"}, headers=admin_headers)
    assert res.status_code == 400
    assert "must be a valid integer" in res.json["error"]

def test_add_test_success(client, admin_headers, mock_permissions):
    payload = {"caseID": 1, "testType": "Toxicology", "sampleType": "Blood"}
    with patch("routes.laboratory.call_procedure"), patch("routes.laboratory.log_audit"):
        res = client.post("/api/laboratory/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["message"] == "Lab test requested."

def test_record_result_missing_field(client, admin_headers, mock_permissions):
    res = client.put("/api/laboratory/1/result", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "'result' field is required" in res.json["error"]

def test_record_result_success(client, admin_headers, mock_permissions):
    payload = {"result": "Negative for alcohol and drugs."}
    with patch("routes.laboratory.execute_write", return_value=1), patch("routes.laboratory.log_audit"):
        res = client.put("/api/laboratory/1/result", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Lab result recorded."
