from unittest.mock import patch

def test_list_reports(client, admin_headers, mock_permissions):
    fake_reports = [{"ReportID": 1, "SerialNo": "REP001"}]
    with patch("routes.reports.execute_query", return_value=fake_reports):
        res = client.get("/api/reports/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_pending_reports(client, admin_headers, mock_permissions):
    fake_pending = [{"ReportID": 2, "Status": "Draft"}]
    with patch("routes.reports.execute_query", return_value=fake_pending):
        res = client.get("/api/reports/pending", headers=admin_headers)
        assert res.status_code == 200

def test_daily_report(client, admin_headers, mock_permissions):
    with patch("routes.reports.execute_query", return_value=[]):
        res = client.get("/api/reports/daily", headers=admin_headers)
        assert res.status_code == 200

def test_monthly_report(client, admin_headers, mock_permissions):
    with patch("routes.reports.execute_query", return_value=[]):
        res = client.get("/api/reports/monthly", headers=admin_headers)
        assert res.status_code == 200

def test_statistical_report(client, admin_headers, mock_permissions):
    with patch("routes.reports.execute_query", return_value=[]):
        res = client.get("/api/reports/statistical", headers=admin_headers)
        assert res.status_code == 200
        assert "caseTypes" in res.json
        assert "staffWorkload" in res.json

def test_create_report_missing_case_id(client, admin_headers, mock_permissions):
    res = client.post("/api/reports/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_create_report_success(client, admin_headers, mock_permissions):
    payload = {
        "caseID": 1,
        "courtName": "High Court",
        "serialNo": "CR-2026-101",
        "status": "Draft"
    }
    with patch("routes.reports.execute_write", return_value=88), patch("routes.reports.log_audit"):
        res = client.post("/api/reports/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["reportID"] == 88

def test_update_report(client, admin_headers, mock_permissions):
    payload = {"status": "Dispatched", "dateDispatched": "2026-07-24"}
    with patch("routes.reports.execute_write", return_value=1), patch("routes.reports.log_audit"):
        res = client.put("/api/reports/88", json=payload, headers=admin_headers)
        assert res.status_code == 200
        assert res.json["message"] == "Report updated."
