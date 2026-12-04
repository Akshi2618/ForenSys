from unittest.mock import patch

def test_list_documents(client, admin_headers, mock_permissions):
    fake_docs = [{"DocumentID": 1, "FileName": "report.pdf"}]
    with patch("routes.documents.execute_query", return_value=fake_docs):
        res = client.get("/api/documents/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_list_documents_invalid_case_id(client, admin_headers, mock_permissions):
    res = client.get("/api/documents/?caseID=invalid", headers=admin_headers)
    assert res.status_code == 400
    assert "Invalid caseID parameter" in res.json["error"]

def test_register_document_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/documents/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_register_document_success(client, admin_headers, mock_permissions):
    payload = {
        "caseID": 1,
        "fileName": "xray.png",
        "filePath": "/uploads/xray.png",
        "documentType": "Image"
    }
    with patch("routes.documents.execute_write", return_value=5), \
         patch("routes.documents.log_audit"):
        res = client.post("/api/documents/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["documentID"] == 5
