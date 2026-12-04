import pytest
from unittest.mock import patch, MagicMock
import db
from app import create_app
from auth_middleware import generate_jwt_token

ALL_PERMISSIONS = [
    "case.create", "case.read", "case.update",
    "patient.create", "patient.read", "patient.update", "patient.delete",
    "evidence.create", "evidence.read", "evidence.custody",
    "postmortem.create", "postmortem.read", "postmortem.update",
    "laboratory.create", "laboratory.read", "laboratory.update",
    "examination.create", "examination.read",
    "mlef.create", "mlef.read",
    "report.create", "report.read", "report.update",
    "staff.create", "staff.read", "staff.update", "staff.delete",
    "audit.read", "audit.export", "backup.manage",
    "document.read", "document.create"
]

@pytest.fixture(autouse=True)
def setup_mock_db_and_permissions():
    # Set dummy pool so get_connection() check passes
    db._pool = MagicMock()
    with patch("app.init_pool"), \
         patch("auth_middleware.get_user_permissions", return_value=ALL_PERMISSIONS):
        yield
    db._pool = None

@pytest.fixture
def mock_permissions():
    return ALL_PERMISSIONS

@pytest.fixture
def app():
    flask_app = create_app()
    flask_app.config.update({
        "TESTING": True,
    })
    yield flask_app

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def admin_headers():
    token = generate_jwt_token(
        user_id=1,
        username="admin",
        user_role="Admin",
        role_id=1
    )
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

@pytest.fixture
def jmo_headers():
    token = generate_jwt_token(
        user_id=2,
        username="dr_smith",
        user_role="JudicialMedicalOfficer",
        role_id=2
    )
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
