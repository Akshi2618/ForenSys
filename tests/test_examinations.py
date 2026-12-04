from unittest.mock import patch

def test_list_examinations_all(client, admin_headers, mock_permissions):
    fake_exams = [{"ExaminationID": 1, "ExaminationType": "Physical"}]
    with patch("routes.examinations.execute_query", return_value=fake_exams):
        res = client.get("/api/examinations/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_list_examinations_by_case(client, admin_headers, mock_permissions):
    fake_exams = [{"ExaminationID": 1, "CaseID": 5}]
    with patch("routes.examinations.execute_query", return_value=fake_exams):
        res = client.get("/api/examinations/?caseID=5", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1

def test_add_examination_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/examinations/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_add_examination_invalid_integer(client, admin_headers, mock_permissions):
    res = client.post("/api/examinations/", json={"caseID": "bad", "staffID": 1}, headers=admin_headers)
    assert res.status_code == 400
    assert "must be valid integers" in res.json["error"]

def test_add_examination_success(client, admin_headers, mock_permissions):
    payload = {
        "caseID": 1,
        "staffID": 2,
        "examinationType": "Clinical",
        "findings": "Minor contusions noted."
    }
    fake_proc = [[{"NewExaminationID": 15}]]
    with patch("routes.examinations.call_procedure", return_value=fake_proc), \
         patch("routes.examinations.log_audit"):
        res = client.post("/api/examinations/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["examinationID"] == 15
