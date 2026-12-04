from unittest.mock import patch

def test_list_evidence(client, admin_headers, mock_permissions):
    fake_items = [{"EvidenceID": 10, "EvidenceType": "Clothing", "CollectorName": "Officer A"}]
    with patch("routes.evidence.execute_query", return_value=fake_items):
        res = client.get("/api/evidence/", headers=admin_headers)
        assert res.status_code == 200
        assert len(res.json) == 1
        assert res.json[0]["EvidenceType"] == "Clothing"

def test_get_evidence(client, admin_headers, mock_permissions):
    fake_item = {"EvidenceID": 10, "EvidenceType": "Clothing"}
    fake_trail = [{"TransferID": 1, "TransferredBy": "Staff A", "TransferredTo": "Staff B"}]
    def side_effect(sql, params, fetchone=False):
        if "ChainOfCustody" in sql:
            return fake_trail
        return fake_item

    with patch("routes.evidence.execute_query", side_effect=side_effect):
        res = client.get("/api/evidence/10", headers=admin_headers)
        assert res.status_code == 200
        assert res.json["evidence"]["EvidenceType"] == "Clothing"
        assert len(res.json["custodyTrail"]) == 1

def test_add_evidence_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/evidence/", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_add_evidence_invalid_case_id(client, admin_headers, mock_permissions):
    res = client.post("/api/evidence/", json={"caseID": "abc", "evidenceType": "Blood"}, headers=admin_headers)
    assert res.status_code == 400
    assert "must be a valid integer" in res.json["error"]

def test_add_evidence_success(client, admin_headers, mock_permissions):
    payload = {
        "caseID": 1,
        "evidenceType": "Blood Specimen",
        "description": "Collected from scene",
        "storageLocation": "Locker #3"
    }
    with patch("routes.evidence.execute_write", return_value=101), \
         patch("routes.evidence.log_audit"):
        res = client.post("/api/evidence/", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["evidenceID"] == 101

def test_transfer_custody_missing_fields(client, admin_headers, mock_permissions):
    res = client.post("/api/evidence/10/transfer", json={}, headers=admin_headers)
    assert res.status_code == 400
    assert "required" in res.json["error"]

def test_transfer_custody_success(client, admin_headers, mock_permissions):
    payload = {
        "transferredBy": "Officer A",
        "transferredTo": "Lab Tech B",
        "purpose": "DNA Analysis"
    }
    with patch("routes.evidence.call_procedure"), patch("routes.evidence.log_audit"):
        res = client.post("/api/evidence/10/transfer", json=payload, headers=admin_headers)
        assert res.status_code == 201
        assert res.json["message"] == "Custody transfer recorded."
