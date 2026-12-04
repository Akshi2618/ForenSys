from unittest.mock import patch

def test_get_audit_logs_filtered(client, admin_headers, mock_permissions):
    fake_logs = [{"AuditID": 1, "Module": "Authentication", "ActionType": "LOGIN_SUCCESS"}]
    with patch("routes.audit.execute_query", return_value=fake_logs):
        res = client.get("/api/audit/?module=Authentication&actionType=LOGIN_SUCCESS", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1
        assert res.json[0]["Module"] == "Authentication"

def test_export_audit_logs_csv(client, admin_headers, mock_permissions):
    fake_logs = [{
        "AuditID": 1,
        "ActionDateTime": "2026-07-24 10:00:00",
        "UserID": 1,
        "Username": "admin",
        "UserRole": "Admin",
        "ActionType": "LOGIN_SUCCESS",
        "Module": "Authentication",
        "TableAffected": "User",
        "RecordID": 1,
        "Details": "User logged in",
        "IPAddress": "127.0.0.1"
    }]
    with patch("routes.audit.execute_query", return_value=fake_logs):
        res = client.get("/api/audit/export", headers=admin_headers)
        assert res.status_code == 200
        assert res.mimetype == "text/csv"
        assert "AuditID,Timestamp,UserID" in res.data.decode("utf-8")
        assert "admin" in res.data.decode("utf-8")
