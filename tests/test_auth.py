from unittest.mock import patch

def test_login_missing_payload(client):
    res = client.post("/api/auth/login", json={})
    assert res.status_code == 400
    assert "Username and password required" in res.json["error"]

def test_login_invalid_credentials(client):
    with patch("routes.auth.execute_query", return_value=None), \
         patch("routes.auth.log_audit"):
        res = client.post("/api/auth/login", json={"username": "wrong", "password": "bad"})
        assert res.status_code == 401
        assert "Invalid credentials" in res.json["error"]

def test_login_success(client):
    fake_user = {
        "UserID": 1,
        "Username": "admin",
        "UserRole": "Admin",
        "RoleID": 1,
        "PasswordHash": "8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918"  # sha256("admin")
    }
    with patch("routes.auth.execute_query", return_value=fake_user), \
         patch("routes.auth.get_user_permissions", return_value=["case.read"]), \
         patch("routes.auth.execute_write", return_value=1), \
         patch("routes.auth.log_audit"):
        res = client.post("/api/auth/login", json={"username": "admin", "password": "admin"})
        assert res.status_code == 200
        data = res.json
        assert data["message"] == "Login successful."
        assert "token" in data
        assert data["userID"] == 1
        assert data["dashboardPath"] == "/admin/dashboard"

def test_logout(client):
    with patch("routes.auth.log_audit"):
        res = client.post("/api/auth/logout")
        assert res.status_code == 200
        assert res.json["message"] == "Logged out."
