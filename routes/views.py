from flask import Blueprint, request, jsonify
from db import execute_query
from auth_middleware import require_permission

views_bp = Blueprint("views", __name__)

@views_bp.get("/case-summary")
@require_permission("case.read")
def case_summary():
    return jsonify(execute_query("SELECT * FROM vw_CaseSummary ORDER BY CaseID DESC")), 200

@views_bp.get("/pending-reports")
@require_permission("report.read")
def pending_reports():
    return jsonify(execute_query("SELECT * FROM vw_PendingCourtReports ORDER BY TrialDate ASC")), 200

@views_bp.get("/evidence-custody")
@require_permission("evidence.read")
def evidence_custody():
    return jsonify(execute_query("SELECT * FROM vw_EvidenceCustodyTrail ORDER BY TransferDateTime DESC")), 200

@views_bp.get("/postmortem-summary")
@require_permission("postmortem.read")
def postmortem_summary():
    return jsonify(execute_query("SELECT * FROM vw_PostmortemSummary ORDER BY DateOfInquest DESC")), 200

@views_bp.get("/pending-lab-tests")
@require_permission("laboratory.read")
def pending_lab_tests():
    return jsonify(execute_query("SELECT * FROM vw_PendingLabTests ORDER BY DateRequested ASC")), 200

@views_bp.get("/daily-case-log")
@require_permission("case.read")
def daily_case_log():
    return jsonify(execute_query("SELECT * FROM vw_DailyCaseLog ORDER BY CaseDate DESC")), 200

@views_bp.get("/staff-workload")
@require_permission("staff.read")
def staff_workload():
    return jsonify(execute_query("SELECT * FROM vw_StaffCaseWorkload ORDER BY TotalCases DESC")), 200

@views_bp.get("/mlef-history")
@require_permission("mlef.read")
def mlef_history():
    return jsonify(execute_query("SELECT * FROM vw_MLEFHistory ORDER BY IssuedDate DESC")), 200

