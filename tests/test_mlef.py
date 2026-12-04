from unittest.mock import patch

def test_list_mlef(client, admin_headers, mock_permissions):
    fake_mlef = [{"MLEFID": 1, "MLEFNumber": "MLEF-100"}]
    with patch("routes.mlef.execute_query", return_value=fake_mlef):
        res = client.get("/api/mlef/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_issue_mlef_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/mlef/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_issue_mlef_invalid_integer(client, admin_headers, mock_permissions):
    payload = {"caseID": "bad", "mlefNumber": "MLEF-101", "issuedBy": 1}
    res = client.post("/api/mlef/", json=payload, headers=admin_headers)
    assert res.status_code == 400
    assert "must be valid integers" in res.json["error"]

def test_issue_mlef_success(client, admin_headers, mock_permissions):
    payload = {
        "caseID": 1,
        "mlefNumber": "MLEF-101",
        "issuedBy": 2,
        "natureOfHarm": "Laceration",
        "categoryOfHurt": "Non-grievous"
    }
    with patch("routes.mlef.call_procedure"), patch("routes.mlef.log_audit"):
        res = client.post("/api/mlef/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["message"] == "MLEF issued successfully."
