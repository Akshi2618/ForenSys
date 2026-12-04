import os
import subprocess

target_dir = r"c:\Users\MSI\OneDrive\Desktop\semester-4\CO2050_database_system\Forensis_backend\role_based_access"
os.makedirs(target_dir, exist_ok=True)

html_path = os.path.join(target_dir, "source_code_str.html")
png_path = os.path.join(target_dir, "source_code_str.png")
png_root_path = r"c:\Users\MSI\OneDrive\Desktop\semester-4\CO2050_database_system\Forensis_backend\source_code_str.png"

tree_text = """Forensis_backend/
│
├── 📜 app.py                   # Main Flask application entry point & route registration
├── 📜 db.py                    # MySQL connection pooling & raw query execution helper
├── 📜 auth_middleware.py       # JWT authentication & @require_permission decorator
├── 📜 audit_service.py        # System audit logging service (records actions to AuditLog table)
│
├── 📁 routes/                  # Backend API Controllers (Flask Blueprints)
│   ├── 📜 __init__.py          # Blueprint aggregator
│   ├── 📜 auth.py              # User login (/api/auth/login) & JWT token generation
│   ├── 📜 patients.py          # Patient demographics management (/api/patients)
│   ├── 📜 cases.py             # Clinical cases management (/api/cases)
│   ├── 📜 examinations.py      # Clinical examinations management (/api/examinations)
│   ├── 📜 mlef.py              # Medico-Legal Examination Forms (/api/mlef)
│   ├── 📜 laboratory.py        # Lab tests & results entry (/api/laboratory)
│   ├── 📜 evidence.py          # Evidence custody & chain of custody (/api/evidence)
│   ├── 📜 postmortem.py        # Autopsies & Cause of Death records (/api/postmortem)
│   ├── 📜 reports.py           # Court medico-legal reports (/api/reports)
│   ├── 📜 staff.py             # Staff directory management (/api/staff)
│   ├── 📜 audit.py             # Security audit logs & CSV export (/api/audit)
│   └── 📜 backup.py            # Automated SQL backup & restore engine (/api/backup)
│
├── 📁 frontend/                # Presentation Layer (HTML / CSS / JavaScript UI)
│   ├── 📜 index.html           # Unified hospital login portal
│   ├── 📜 dashboard.html       # Role-tailored dynamic user dashboard
│   ├── 📜 403.html             # Access Denied page for unauthorized requests
│   ├── 📜 patients.html        # Patient intake & management page
│   ├── 📜 cases.html           # Clinical cases management page
│   ├── 📜 examinations.html   # Clinical examination entry page
│   ├── 📜 mlef.html            # MLEF form issuing page
│   ├── 📜 laboratory.html      # Lab test queue & result recording page
│   ├── 📜 evidence.html        # Evidence vault & chain of custody page
│   ├── 📜 postmortem.html      # Autopsy & Cause of Death recording page
│   ├── 📜 reports.html         # Medico-legal court reports page
│   ├── 📜 staff.html           # Staff directory page
│   ├── 📜 audit.html           # Audit trail viewer & backup center page
│   │
│   ├── 📁 css/
│   │   └── 📜 styles.css       # Global dark forensic design tokens & component styles
│   └── 📁 js/
│       ├── 📜 api.js           # Centralized API fetch client with JWT Bearer headers
│       └── 📜 app.js           # Session auth state, permission checks & dynamic navigation
│
├── 📁 role_based_access/       # RBAC Documentation Artifacts
│   ├── 📜 role_based_access_control.pdf   # Complete PDF specification
│   └── 📜 role_based_access_control.html  # HTML source for PDF generation
│
├── 📜 schema.sql               # Complete MySQL database DDL (21 Tables, 8 Views, 8 Procedures, 8 Triggers)
└── 📜 seed_data.sql            # Sample data insert script (7 Roles, 41 Permissions, 73 Mappings, 10 Staff)"""

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Source Code Structure</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: #0b0f19;
      font-family: 'Consolas', 'Fira Code', 'Courier New', monospace;
      padding: 30px;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
    }}
    .window-card {{
      background: #111827;
      border: 1px solid #1e293b;
      border-radius: 12px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.6);
      width: 1000px;
      overflow: hidden;
    }}
    .window-header {{
      background: #1e293b;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid #334155;
    }}
    .window-dots {{
      display: flex;
      gap: 8px;
    }}
    .dot {{
      width: 12px;
      height: 12px;
      border-radius: 50%;
    }}
    .dot-red {{ background: #ef4444; }}
    .dot-yellow {{ background: #f59e0b; }}
    .dot-green {{ background: #10b981; }}
    .window-title {{
      color: #94a3b8;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.05em;
    }}
    .code-body {{
      padding: 24px 28px;
      color: #e2e8f0;
      font-size: 13.5px;
      line-height: 1.6;
      white-space: pre;
      overflow-x: auto;
    }}
    .folder {{ color: #60a5fa; font-weight: bold; }}
    .file {{ color: #38bdf8; }}
    .comment {{ color: #64748b; font-style: italic; }}
    .root {{ color: #f43f5e; font-weight: bold; font-size: 15px; }}
  </style>
</head>
<body>
  <div class="window-card">
    <div class="window-header">
      <div class="window-dots">
        <div class="dot dot-red"></div>
        <div class="dot dot-yellow"></div>
        <div class="dot dot-green"></div>
      </div>
      <div class="window-title">ForenSys — Source Code Structure</div>
      <div></div>
    </div>
    <div class="code-body">{tree_text}</div>
  </div>
</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Wrote HTML source to: {html_path}")

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

cmd = [
    edge_exe,
    "--headless",
    "--disable-gpu",
    "--window-size=1080,1400",
    f"--screenshot={png_path}",
    html_path
]

print("Executing Edge PNG screenshot...")
result = subprocess.run(cmd, capture_output=True, text=True)

# Copy to root path as well
if os.path.exists(png_path) and os.path.getsize(png_path) > 0:
    import shutil
    shutil.copyfile(png_path, png_root_path)
    print(f"SUCCESS! PNG created at: {png_path} (Size: {os.path.getsize(png_path)} bytes)")
    print(f"Copied PNG to root at: {png_root_path}")
else:
    print("PNG generation failed:", result.stderr)
