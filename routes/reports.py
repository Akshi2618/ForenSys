from flask import Blueprint, request, jsonify
from db import execute_query, execute_write
from auth_middleware import require_permission, get_current_user
from audit_service import log_audit

reports_bp = Blueprint("reports", __name__)

@reports_bp.get("/")
@require_permission("report.read")
def list_reports():
    rows = execute_query("SELECT r.*, cc.ReferenceNo, s.FullName AS AuthorName FROM MedicoLegalReport r JOIN ClinicalCase cc ON r.CaseID = cc.CaseID JOIN Staff s ON r.StaffID = s.StaffID ORDER BY r.DateIssued DESC LIMIT 100")
    return jsonify(rows), 200

@reports_bp.get("/pending")
@require_permission("report.read")
def pending_reports():
    rows = execute_query("SELECT * FROM vw_PendingCourtReports ORDER BY TrialDate")
    return jsonify(rows), 200

@reports_bp.get("/daily")
@require_permission("report.read")
def daily_report():
    rows = execute_query("SELECT * FROM vw_DailyCaseLog ORDER BY CaseDate DESC")
    return jsonify(rows), 200

@reports_bp.get("/monthly")
@require_permission("report.read")
def monthly_report():
    rows = execute_query("""
        SELECT 
            DATE_FORMAT(IncidentDate, '%Y-%m') AS YearMonth,
            COUNT(*) AS TotalCases,
            SUM(CASE WHEN Status = 'Open' THEN 1 ELSE 0 END) AS OpenCases,
            SUM(CASE WHEN Status = 'Closed' THEN 1 ELSE 0 END) AS ClosedCases,
            SUM(CASE WHEN Status = 'PendingCourt' THEN 1 ELSE 0 END) AS PendingCourtCases
        FROM ClinicalCase
        GROUP BY DATE_FORMAT(IncidentDate, '%Y-%m')
        ORDER BY YearMonth DESC
    """)
    return jsonify(rows), 200

@reports_bp.get("/statistical")
@require_permission("report.read")
def statistical_report():
    case_types = execute_query("""
        SELECT ct.CaseTypeName, COUNT(c.CaseID) AS TotalCases
        FROM CaseType ct
        LEFT JOIN ClinicalCase c ON ct.CaseTypeID = c.CaseTypeID
        GROUP BY ct.CaseTypeID, ct.CaseTypeName
    """)
    staff_workload = execute_query("SELECT * FROM vw_StaffCaseWorkload ORDER BY TotalCases DESC")
    status_summary = execute_query("""
        SELECT Status, COUNT(*) AS Count FROM ClinicalCase GROUP BY Status
    """)
    return jsonify({
        "caseTypes": case_types,
        "staffWorkload": staff_workload,
        "statusSummary": status_summary
    }), 200

@reports_bp.post("/")
@require_permission("report.create")
def create_report():
    u = get_current_user()
    d = request.get_json(force=True) or {}
    if d.get("caseID") is None:
        return jsonify({"error": "'caseID' is required."}), 400

    try:
        case_id = int(d["caseID"])
        staff_id = int(d["staffID"]) if d.get("staffID") is not None else None
    except (ValueError, TypeError):
        return jsonify({"error": "'caseID' and 'staffID' must be valid integers."}), 400

    new_id = execute_write(
        """INSERT INTO MedicoLegalReport (CaseID, StaffID, CourtName, SerialNo, DateIssued, TrialDate, Status)
           VALUES (%s, %s, %s, %s, %s, %s, %s)""",
        (case_id, staff_id, d.get("courtName"), d.get("serialNo"), d.get("dateIssued"), d.get("trialDate"), d.get("status", "Draft")),
    )

    log_audit(
        action_type="CREATE",
        module="Reports",
        table_affected="MedicoLegalReport",
        record_id=new_id,
        details=f"Drafted Medico-Legal Court Report '{d.get('serialNo')}' for Court '{d.get('courtName')}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Report created.", "reportID": new_id}), 201

@reports_bp.put("/<int:report_id>")
@require_permission("report.update")
def update_report(report_id):
    u = get_current_user()
    d = request.get_json(force=True)
    execute_write(
        """UPDATE MedicoLegalReport
           SET Status = COALESCE(%s, Status),
               DateDispatched = COALESCE(%s, DateDispatched)
           WHERE ReportID = %s""",
        (d.get("status"), d.get("dateDispatched"), report_id),
    )

    log_audit(
        action_type="UPDATE",
        module="Reports",
        table_affected="MedicoLegalReport",
        record_id=report_id,
        details=f"Updated Medico-Legal Report ID {report_id} status to '{d.get('status')}'",
        user_id=u.get("userID"),
        username=u.get("username"),
        user_role=u.get("role")
    )

    return jsonify({"message": "Report updated."}), 200
