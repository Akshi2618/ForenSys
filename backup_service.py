import os
import datetime
import db

BACKUP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backups")

def ensure_backup_dir():
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR, exist_ok=True)

def create_database_backup():
    """Generates a complete SQL dump of ForenSys_db (schema + data)"""
    ensure_backup_dir()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"ForenSys_db_backup_{timestamp}.sql"
    filepath = os.path.join(BACKUP_DIR, filename)

    db.init_pool()
    conn = db.get_connection()
    cur = conn.cursor(dictionary=False)

    lines = []
    lines.append(f"-- ============================================================")
    lines.append(f"-- ForenSys Database Automated Backup")
    lines.append(f"-- Backup Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"-- ============================================================")
    lines.append("")
    lines.append("CREATE DATABASE IF NOT EXISTS ForenSys_db DEFAULT CHARACTER SET utf8mb4;")
    lines.append("USE ForenSys_db;")
    lines.append("SET FOREIGN_KEY_CHECKS = 0;")
    lines.append("")

    # List of tables in correct creation order
    tables = [
        "Staff", "User", "Patient", "CaseType", "ClinicalCase",
        "Examination", "MLEFRecord", "Referral", "Review", "LaboratoryTest",
        "MedicoLegalReport", "CourtDocument", "Evidence", "ChainOfCustody",
        "PostmortemCase", "PMRecord", "Document", "AuditLog"
    ]

    for table in tables:
        lines.append(f"-- Table structure for {table}")
        lines.append(f"DROP TABLE IF EXISTS `{table}`;")
        try:
            cur.execute(f"SHOW CREATE TABLE `{table}`")
            row = cur.fetchone()
            if row:
                lines.append(f"{row[1]};")
                lines.append("")

            # Export table data
            cur.execute(f"SELECT * FROM `{table}`")
            rows = cur.fetchall()
            if rows:
                cur.execute(f"SHOW COLUMNS FROM `{table}`")
                cols = [f"`{c[0]}`" for c in cur.fetchall()]
                cols_str = ", ".join(cols)
                lines.append(f"-- Data for {table}")
                
                for r in rows:
                    vals = []
                    for val in r:
                        if val is None:
                            vals.append("NULL")
                        elif isinstance(val, (int, float)):
                            vals.append(str(val))
                        elif isinstance(val, (datetime.date, datetime.datetime)):
                            vals.append(f"'{val.strftime('%Y-%m-%d %H:%M:%S')}'")
                        elif isinstance(val, bytes):
                            vals.append(f"'{val.decode('utf-8', errors='ignore')}'")
                        else:
                            escaped = str(val).replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n").replace("\r", "\\r")
                            vals.append(f"'{escaped}'")
                    vals_str = ", ".join(vals)
                    lines.append(f"INSERT INTO `{table}` ({cols_str}) VALUES ({vals_str});")
                lines.append("")
        except Exception as e:
            lines.append(f"-- Error dumping table {table}: {e}")

    lines.append("SET FOREIGN_KEY_CHECKS = 1;")
    lines.append("-- ============================================================")
    lines.append("-- End of Backup")
    lines.append("-- ============================================================")

    sql_content = "\n".join(lines)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(sql_content)

    cur.close()
    conn.close()

    file_size = os.path.getsize(filepath)
    return {
        "filename": filename,
        "filepath": filepath,
        "sizeBytes": file_size,
        "sizeFormatted": f"{file_size / 1024:.1f} KB",
        "createdAt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def list_backups():
    ensure_backup_dir()
    backups = []
    for f in os.listdir(BACKUP_DIR):
        if f.endswith(".sql"):
            p = os.path.join(BACKUP_DIR, f)
            st = os.stat(p)
            backups.append({
                "filename": f,
                "sizeBytes": st.st_size,
                "sizeFormatted": f"{st.st_size / 1024:.1f} KB",
                "createdAt": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            })
    backups.sort(key=lambda x: x["createdAt"], reverse=True)
    return backups

def restore_database_backup(filename):
    ensure_backup_dir()
    filepath = os.path.join(BACKUP_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Backup file {filename} not found.")

    with open(filepath, "r", encoding="utf-8") as f:
        sql_script = f.read()

    db.init_pool()
    conn = db.get_connection()
    cur = conn.cursor()

    statements = sql_script.split(";")
    executed = 0
    for stmt in statements:
        stmt = stmt.strip()
        if stmt and not stmt.startswith("--") and not stmt.upper().startswith("USE "):
            try:
                cur.execute(stmt)
                while cur.nextset():
                    pass
                executed += 1
            except Exception as e:
                pass

    conn.commit()
    cur.close()
    conn.close()
    return executed
