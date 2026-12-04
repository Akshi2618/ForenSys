from unittest.mock import patch

def test_view_case_summary(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[{"CaseID": 1}]):
        res = client.get("/api/views/case-summary", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_view_pending_reports(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/pending-reports", headers=admin_headers)
        assert res.status_code == 200

def test_view_evidence_custody(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/evidence-custody", headers=admin_headers)
        assert res.status_code == 200

def test_view_postmortem_summary(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/postmortem-summary", headers=admin_headers)
        assert res.status_code == 200

def test_view_pending_lab_tests(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/pending-lab-tests", headers=admin_headers)
        assert res.status_code == 200

def test_view_daily_case_log(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/daily-case-log", headers=admin_headers)
        assert res.status_code == 200

def test_view_staff_workload(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/staff-workload", headers=admin_headers)
        assert res.status_code == 200

def test_view_mlef_history(client, admin_headers, mock_permissions):
    with patch("routes.views.execute_query", return_value=[]):
        res = client.get("/api/views/mlef-history", headers=admin_headers)
        assert res.status_code == 200
