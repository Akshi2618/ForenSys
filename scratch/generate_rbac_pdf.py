import os
import subprocess

# Ensure target directory exists
target_dir = r"c:\Users\MSI\OneDrive\Desktop\semester-4\CO2050_database_system\Forensis_backend\role_based_access"
os.makedirs(target_dir, exist_ok=True)

html_path = os.path.join(target_dir, "role_based_access_control.html")
pdf_path = os.path.join(target_dir, "role_based_access_control.pdf")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>ForenSys — Role-Based Access Control (RBAC) Specification</title>
  <style>
    @page {
      size: A4;
      margin: 18mm 15mm 18mm 15mm;
    }
    body {
      font-family: 'Segoe UI', Helvetica, Arial, sans-serif;
      color: #1e293b;
      line-height: 1.5;
      font-size: 10.5pt;
      background: #ffffff;
    }
    .header-banner {
      background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #0284c7 100%);
      color: #ffffff;
      padding: 24px 28px;
      border-radius: 10px;
      margin-bottom: 24px;
    }
    .header-banner h1 {
      margin: 0 0 6px 0;
      font-size: 22pt;
      font-weight: 700;
      letter-spacing: -0.5px;
    }
    .header-banner p {
      margin: 0;
      font-size: 11pt;
      color: #cbd5e1;
    }
    .doc-meta {
      display: flex;
      gap: 20px;
      margin-top: 14px;
      font-size: 9pt;
      color: #94a3b8;
      border-top: 1px solid rgba(255,255,255,0.15);
      padding-top: 10px;
    }
    h2 {
      color: #0f172a;
      font-size: 14pt;
      border-bottom: 2px solid #0284c7;
      padding-bottom: 5px;
      margin-top: 22px;
      margin-bottom: 12px;
    }
    h3 {
      color: #0369a1;
      font-size: 11.5pt;
      margin-top: 16px;
      margin-bottom: 6px;
    }
    p {
      margin-bottom: 10px;
    }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 8.5pt;
      font-weight: 600;
      font-family: monospace;
    }
    .badge-blue { background: #e0f2fe; color: #0369a1; }
    .badge-purple { background: #f3e8ff; color: #7e22ce; }
    .badge-green { background: #dcfce7; color: #15803d; }
    .badge-amber { background: #fef3c7; color: #b45309; }
    .badge-red { background: #fee2e2; color: #b91c1c; }

    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
      margin-bottom: 16px;
      font-size: 9.5pt;
    }
    th, td {
      border: 1px solid #cbd5e1;
      padding: 7px 10px;
      text-align: left;
      vertical-align: top;
    }
    th {
      background-color: #f1f5f9;
      color: #0f172a;
      font-weight: 700;
    }
    tr:nth-child(even) {
      background-color: #f8fafc;
    }
    .role-box {
      border: 1px solid #e2e8f0;
      border-left: 4px solid #0284c7;
      border-radius: 6px;
      padding: 12px 16px;
      margin-bottom: 14px;
      background: #fafafa;
      page-break-inside: avoid;
    }
    .role-box h4 {
      margin: 0 0 6px 0;
      font-size: 11pt;
      color: #0f172a;
    }
    .role-box ul {
      margin: 4px 0 0 18px;
      padding: 0;
    }
    .role-box li {
      margin-bottom: 3px;
    }
    .security-layer {
      background: #f0f9ff;
      border: 1px solid #bae6fd;
      border-radius: 6px;
      padding: 10px 14px;
      margin-bottom: 10px;
    }
    .security-layer strong {
      color: #0369a1;
    }
    .page-break {
      page-break-before: always;
    }
  </style>
</head>
<body>

  <!-- Title Banner -->
  <div class="header-banner">
    <h1>ForenSys — Role-Based Access Control (RBAC)</h1>
    <p>Official Architecture, Permission Matrix & Security Specification Document</p>
    <div class="doc-meta">
      <span><strong>Department:</strong> Forensic Medicine</span>
      <span><strong>Standard:</strong> Hospital Legal & Medical RBAC Standard</span>
      <span><strong>Version:</strong> 2.0 (Granular Permission Engine)</span>
    </div>
  </div>

  <!-- Executive Summary -->
  <h2>1. Executive Summary</h2>
  <p>
    The <strong>ForenSys Forensic Medical Department System</strong> implements a hospital-standard <strong>Role-Based Access Control (RBAC)</strong> and security audit architecture. Rather than relying on generic CRUD permissions (e.g. <em>Patient = CRUD</em>), the application enforces authorization via <strong>41 individual, fine-grained permission codes</strong> (e.g. <code>patient.create</code>, <code>case.read</code>, <code>examination.create</code>, <code>laboratory.update</code>, <code>postmortem.update</code>, <code>report.dispatch</code>).
  </p>
  <p>
    This design guarantees strict separation of responsibilities between clinical doctors, forensic pathologists, nursing staff, evidence custody officers, laboratory analysts, and administrative clerks.
  </p>

  <!-- Database Schema Architecture -->
  <h2>2. Database Schema & RBAC Infrastructure</h2>
  <p>
    The RBAC engine is backed by a 3-tier database structure in MySQL (<code>ForenSys_db</code>):
  </p>
  <table>
    <thead>
      <tr>
        <th>Table Name</th>
        <th>Primary Key</th>
        <th>Description & Role in Authorization</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong><code>Role</code></strong></td>
        <td><code>RoleID</code></td>
        <td>Defines the 7 official hospital roles (<code>Admin</code>, <code>JudicialMedicalOfficer</code>, <code>Pathologist</code>, <code>Nurse</code>, <code>EvidenceOfficer</code>, <code>LabTechnician</code>, <code>Clerk</code>).</td>
      </tr>
      <tr>
        <td><strong><code>Permission</code></strong></td>
        <td><code>PermissionID</code></td>
        <td>Defines 41 unique, granular permission codes spanning 11 functional modules.</td>
      </tr>
      <tr>
        <td><strong><code>RolePermission</code></strong></td>
        <td><code>(RoleID, PermissionID)</code></td>
        <td>Junction table mapping granted permission IDs to each specific hospital role.</td>
      </tr>
      <tr>
        <td><strong><code>User</code></strong></td>
        <td><code>UserID</code></td>
        <td>Stores authenticated user credentials, <code>SHA-256</code> password hashes, and links to <code>RoleID</code>.</td>
      </tr>
      <tr>
        <td><strong><code>AuditLog</code></strong></td>
        <td><code>AuditID</code></td>
        <td>Captures <code>UserID</code>, <code>Username</code>, <code>UserRole</code>, <code>ActionType</code>, <code>Module</code>, <code>TableAffected</code>, <code>RecordID</code>, <code>Details</code>, and <code>IPAddress</code>.</td>
      </tr>
    </tbody>
  </table>

  <div class="page-break"></div>

  <!-- Role Specifications -->
  <h2>3. Detailed Hospital Role Specifications (7 Roles)</h2>

  <div class="role-box" style="border-left-color: #7e22ce;">
    <h4>👑 1. System Administrator (<code>Admin</code>)</h4>
    <p><strong>Role Summary:</strong> System Administration, IT Support, Audit Monitoring & Database Recovery Manager.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Full control over staff directory (<code>staff.*</code>), reading/exporting security audit logs (<code>audit.read</code>, <code>audit.export</code>), and executing automated database backups & restores (<code>backup.manage</code>).</li>
      <li><strong>Medical Data Integrity Restriction:</strong> Read-only access to medical case files; strictly prohibited from creating or modifying clinical examination findings, lab test results, autopsy findings, or cause of death records.</li>
      <li><strong>Custom Dashboard Modules:</strong> Staff Directory Manager, Live Security Audit Log Trail, 1-Click Database Backup & Recovery Panel.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #0284c7;">
    <h4>🩺 2. Judicial Medical Officer (<code>JudicialMedicalOfficer</code> / JMO)</h4>
    <p><strong>Role Summary:</strong> Senior Forensic Medical Doctor examining living victims and issuing legal certificates.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Registering and updating clinical cases (<code>case.*</code>), conducting physical examinations (<code>examination.*</code>), issuing Medico-Legal Examination Forms (<code>mlef.*</code>), drafting & dispatching High Court Medico-Legal Reports (<code>report.*</code>).</li>
      <li><strong>Custom Dashboard Modules:</strong> Active Clinical Cases Workspace, Examination Recorder, MLEF Certificate Generator, Court Reports Dispatch Desk.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #0d9488;">
    <h4>🔬 3. Forensic Pathologist (<code>Pathologist</code>)</h4>
    <p><strong>Role Summary:</strong> Autopsy Specialist examining postmortem cases, recording Cause of Death, and evaluating histology.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Scheduling & performing autopsies (<code>postmortem.*</code>), ordering & entering laboratory histology tests (<code>laboratory.*</code>), reviewing clinical history (<code>case.read</code>, <code>examination.read</code>).</li>
      <li><strong>Custom Dashboard Modules:</strong> Scheduled Autopsies Portal, Postmortem Record & Cause of Death (Ia, Ib, Ic, II) Form, Histology & Laboratory Requests.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #16a34a;">
    <h4>👩‍⚕️ 4. Clinical Nurse (<code>Nurse</code>)</h4>
    <p><strong>Role Summary:</strong> Patient Check-In, Clinical Reception, and Doctor Assistance.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Patient demographics management (<code>patient.create</code>, <code>patient.read</code>, <code>patient.update</code>), recording examination check-ins (<code>examination.create</code>, <code>examination.update</code>).</li>
      <li><strong>Restrictions:</strong> Cannot delete patient files, register postmortems, or issue legal MLEF certificates.</li>
      <li><strong>Custom Dashboard Modules:</strong> Patient Intake Desk, Active Clinical Cases List, Examination Check-In Panel.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #dc2626;">
    <h4>🔒 5. Evidence Officer (<code>EvidenceOfficer</code>)</h4>
    <p><strong>Role Summary:</strong> Forensic Evidence Locker Manager & Chain of Custody Guardian.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Logging physical/biological evidence items (<code>evidence.create</code>, <code>evidence.read</code>, <code>evidence.update</code>, <code>evidence.delete</code>), logging chain of custody transfers (<code>evidence.custody</code>).</li>
      <li><strong>Custom Dashboard Modules:</strong> Evidence Vault & Locker Status, Chain of Custody Transfer Trail, High Court Exhibit Log.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #d97706;">
    <h4>🧪 6. Laboratory Technician (<code>LabTechnician</code>)</h4>
    <p><strong>Role Summary:</strong> Laboratory Test Analyst performing blood, toxicology, and DNA screens.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Ordering and viewing laboratory tests (<code>laboratory.create</code>, <code>laboratory.read</code>), recording official lab test results (<code>laboratory.update</code>).</li>
      <li><strong>Custom Dashboard Modules:</strong> Pending Laboratory Test Queue, Quick Result Entry Panel, Completed Lab Results History.</li>
    </ul>
  </div>

  <div class="role-box" style="border-left-color: #4f46e5;">
    <h4>📋 7. Department Clerk (<code>Clerk</code>)</h4>
    <p><strong>Role Summary:</strong> Department Records Clerk & Front Desk Intake Administrator.</p>
    <ul>
      <li><strong>Granted Capabilities:</strong> Patient registration (<code>patient.create</code>, <code>patient.read</code>, <code>patient.update</code>), case intake registration (<code>case.create</code>, <code>case.read</code>, <code>case.update</code>), drafting MLEF records (<code>mlef.create</code>, <code>mlef.read</code>, <code>mlef.update</code>), court report drafting (<code>report.create</code>, <code>report.read</code>, <code>report.update</code>).</li>
      <li><strong>Custom Dashboard Modules:</strong> Patient Registration Desk, Case File Intake Desk, Draft MLEF Form Preparer.</li>
    </ul>
  </div>

  <div class="page-break"></div>

  <!-- Permission Code Matrix Table -->
  <h2>4. Complete Granular Permission Code Matrix (41 Permissions)</h2>
  <table>
    <thead>
      <tr>
        <th>Module</th>
        <th>Permission Code</th>
        <th>Description</th>
        <th>Authorized Roles</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Patients</strong></td>
        <td><code>patient.create</code><br><code>patient.read</code><br><code>patient.update</code><br><code>patient.delete</code></td>
        <td>Register, view, edit, or remove patient demographic profiles & BHT numbers.</td>
        <td>Admin, JMO, Nurse, Clerk</td>
      </tr>
      <tr>
        <td><strong>Clinical Cases</strong></td>
        <td><code>case.create</code><br><code>case.read</code><br><code>case.update</code><br><code>case.delete</code></td>
        <td>Intake, view, update status, or close clinical case files.</td>
        <td>Admin, JMO, Nurse, Clerk, Pathologist, Evidence, Lab Tech</td>
      </tr>
      <tr>
        <td><strong>Examinations</strong></td>
        <td><code>examination.create</code><br><code>examination.read</code><br><code>examination.update</code><br><code>examination.delete</code></td>
        <td>Conduct physical examinations and document injury findings.</td>
        <td>JMO, Pathologist, Nurse</td>
      </tr>
      <tr>
        <td><strong>MLEF</strong></td>
        <td><code>mlef.create</code><br><code>mlef.read</code><br><code>mlef.update</code><br><code>mlef.delete</code></td>
        <td>Issue Medico-Legal Examination Form certificates.</td>
        <td>JMO, Clerk (Draft)</td>
      </tr>
      <tr>
        <td><strong>Laboratory</strong></td>
        <td><code>laboratory.create</code><br><code>laboratory.read</code><br><code>laboratory.update</code><br><code>laboratory.delete</code></td>
        <td>Order lab tests and record toxicology/DNA/blood test results.</td>
        <td>Pathologist, Lab Tech, JMO</td>
      </tr>
      <tr>
        <td><strong>Evidence</strong></td>
        <td><code>evidence.create</code><br><code>evidence.read</code><br><code>evidence.update</code><br><code>evidence.delete</code><br><code>evidence.custody</code></td>
        <td>Log physical exhibits and record chain of custody transfer signatures.</td>
        <td>Evidence Officer, JMO, Pathologist</td>
      </tr>
      <tr>
        <td><strong>Postmortem</strong></td>
        <td><code>postmortem.create</code><br><code>postmortem.read</code><br><code>postmortem.update</code><br><code>postmortem.delete</code></td>
        <td>Schedule autopsies, record PM findings, and enter Cause of Death (Ia, Ib, Ic, II).</td>
        <td>Pathologist, JMO</td>
      </tr>
      <tr>
        <td><strong>Court Reports</strong></td>
        <td><code>report.create</code><br><code>report.read</code><br><code>report.update</code><br><code>report.delete</code><br><code>report.dispatch</code></td>
        <td>Draft, finalize, and dispatch court reports to High Court registries.</td>
        <td>JMO, Pathologist, Clerk (Draft)</td>
      </tr>
      <tr>
        <td><strong>Staff Directory</strong></td>
        <td><code>staff.create</code><br><code>staff.read</code><br><code>staff.update</code><br><code>staff.delete</code></td>
        <td>View staff directory, assign examiners, and manage staff accounts.</td>
        <td>Admin (Full Manage), All Roles (Read)</td>
      </tr>
      <tr>
        <td><strong>Audit & System</strong></td>
        <td><code>audit.read</code><br><code>audit.export</code><br><code>backup.manage</code></td>
        <td>View security audit trail, export audit CSV, and execute DB backup/restore.</td>
        <td>Admin</td>
      </tr>
    </tbody>
  </table>

  <!-- Four-Layer Security Architecture -->
  <h2>5. Four-Layer Security & RBAC Enforcement Engine</h2>
  
  <div class="security-layer">
    <strong>Layer 1: Signed JWT Token Authentication</strong><br>
    Upon authenticating at <code>/api/auth/login</code>, the server generates a 24-hour signed JWT token containing <code>userID</code>, <code>username</code>, <code>role</code>, and the complete array of granted permission codes.
  </div>

  <div class="security-layer">
    <strong>Layer 2: Backend API Protection (<code>@require_permission</code> Decorator)</strong><br>
    Every Flask blueprint endpoint verifies the Bearer JWT token and checks if the required permission code is present. Missing permissions immediately return HTTP 403 Forbidden (<code>{"error": "You are not authorized to access this resource."}</code>).
  </div>

  <div class="security-layer">
    <strong>Layer 3: Frontend Route Guards & Dynamic Sidebar Navigation</strong><br>
    The navigation sidebar dynamically filters menu options so users only see authorized modules. Navigating directly to an unauthorized URL triggers <code>Auth.require(permissionCode)</code>, redirecting the browser to the <strong>403 Access Denied page</strong> (<code>403.html</code>).
  </div>

  <div class="security-layer">
    <strong>Layer 4: System Security Audit Trail (<code>AuditLog</code> Table)</strong><br>
    Captures all system events (logins, logouts, record creations, updates, deletions, access denials, backup events) with timestamp, username, role, module, affected table, record ID, and IP address. Includes 1-click <strong>CSV Export</strong>.
  </div>

  <!-- Demo Accounts Table -->
  <h2>6. System Demo Accounts Matrix</h2>
  <p>All demo accounts are configured with password <code>Password123</code> (hashed via SHA-256 in MySQL):</p>
  <table>
    <thead>
      <tr>
        <th>Username</th>
        <th>Password</th>
        <th>Hospital Role</th>
        <th>Primary Module Access</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>admin</code></td>
        <td><code>Password123</code></td>
        <td>Admin</td>
        <td>Staff Directory, Audit Trail, Backup & Recovery</td>
      </tr>
      <tr>
        <td><code>dr_nimal</code></td>
        <td><code>Password123</code></td>
        <td>JudicialMedicalOfficer</td>
        <td>Clinical Cases, Examinations, MLEF, Court Reports</td>
      </tr>
      <tr>
        <td><code>dr_priya</code></td>
        <td><code>Password123</code></td>
        <td>JudicialMedicalOfficer</td>
        <td>Clinical Cases, Examinations, MLEF, Court Reports</td>
      </tr>
      <tr>
        <td><code>dr_ravi</code></td>
        <td><code>Password123</code></td>
        <td>Pathologist</td>
        <td>Postmortem Autopsies, Cause of Death Records, Lab Tests</td>
      </tr>
      <tr>
        <td><code>kamala</code></td>
        <td><code>Password123</code></td>
        <td>Nurse</td>
        <td>Patient Directory, Examination Check-Ins</td>
      </tr>
      <tr>
        <td><code>sanath</code></td>
        <td><code>Password123</code></td>
        <td>EvidenceOfficer</td>
        <td>Evidence Vault, Storage Lockers, Chain of Custody Trail</td>
      </tr>
      <tr>
        <td><code>roshan</code></td>
        <td><code>Password123</code></td>
        <td>LabTechnician</td>
        <td>Pending Lab Queue, Sample Analysis, Result Filing</td>
      </tr>
      <tr>
        <td><code>dilani</code></td>
        <td><code>Password123</code></td>
        <td>Clerk</td>
        <td>Patient Registration, Case Intake, Draft MLEF Records</td>
      </tr>
    </tbody>
  </table>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Wrote HTML source to: {html_path}")

# Run Microsoft Edge Headless to print HTML directly to PDF
edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

cmd = [
    edge_exe,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_path
]

print("Executing Edge PDF generation...")
result = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
    print(f"SUCCESS! PDF created at: {pdf_path} (Size: {os.path.getsize(pdf_path)} bytes)")
else:
    print("PDF generation failed:", result.stderr)
