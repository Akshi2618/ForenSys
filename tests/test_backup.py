from unittest.mock import patch

def test_get_backups(client, admin_headers, mock_permissions):
    fake_list = [{"filename": "backup_2026-07-24.sql", "size": "1.2 MB"}]
    with patch("backup_service.list_backups", return_value=fake_list):
        res = client.get("/api/backup/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_create_backup(client, admin_headers, mock_permissions):
    fake_res = {"filename": "backup_2026-07-24.sql", "fileSize": "1.2 MB"}
    with patch("backup_service.create_database_backup", return_value=fake_res), \
         patch("routes.backup.log_audit"):
        res = client.post("/api/backup/create", headers=admin_headers)
        assert res.status_code == 201
        assert "created successfully" in res.json["message"]

def test_download_backup_not_found(client, admin_headers, mock_permissions):
    with patch("routes.backup.send_from_directory", side_effect=Exception("File not found")):
        res = client.get("/api/backup/download/nonexistent.sql", headers=admin_headers)
        assert res.status_code == 404
        assert "File not found" in res.json["error"]

def test_restore_backup_success(client, admin_headers, mock_permissions):
    with patch("backup_service.restore_database_backup", return_value=45), \
         patch("routes.backup.log_audit"):
        res = client.post("/api/backup/restore/backup_2026-07-24.sql", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["statementsExecuted"] == 45
