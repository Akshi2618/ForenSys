from .auth import auth_bp
from .staff import staff_bp
from .patients import patients_bp
from .cases import cases_bp
from .examinations import examinations_bp
from .mlef import mlef_bp
from .evidence import evidence_bp
from .laboratory import laboratory_bp
from .postmortem import postmortem_bp
from .reports import reports_bp
from .documents import documents_bp
from .views import views_bp
from .backup import backup_bp
from .audit import audit_bp

def register_blueprints(app):
    prefix = "/api"
    app.register_blueprint(auth_bp,         url_prefix=f"{prefix}/auth")
    app.register_blueprint(staff_bp,        url_prefix=f"{prefix}/staff")
    app.register_blueprint(patients_bp,     url_prefix=f"{prefix}/patients")
    app.register_blueprint(cases_bp,        url_prefix=f"{prefix}/cases")
    app.register_blueprint(examinations_bp, url_prefix=f"{prefix}/examinations")
    app.register_blueprint(mlef_bp,         url_prefix=f"{prefix}/mlef")
    app.register_blueprint(evidence_bp,     url_prefix=f"{prefix}/evidence")
    app.register_blueprint(laboratory_bp,   url_prefix=f"{prefix}/laboratory")
    app.register_blueprint(postmortem_bp,   url_prefix=f"{prefix}/postmortem")
    app.register_blueprint(reports_bp,      url_prefix=f"{prefix}/reports")
    app.register_blueprint(documents_bp,    url_prefix=f"{prefix}/documents")
    app.register_blueprint(views_bp,        url_prefix=f"{prefix}/views")
    app.register_blueprint(backup_bp,       url_prefix=f"{prefix}/backup")
    app.register_blueprint(audit_bp,        url_prefix=f"{prefix}/audit")
