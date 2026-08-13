import pytest

from app import app as flask_app


@pytest.fixture()
def client():
    """Create a Flask test client."""
    flask_app.config.update(TESTING=True)

    with flask_app.test_client() as test_client:
        yield test_client


def test_home_page(client):
    """Confirm that the home page loads successfully."""
    response = client.get("/")

    assert response.status_code == 200
    assert b"Cloud Migration Readiness Dashboard" in response.data


def test_team_page(client):
    """Confirm that the team page shows the team members."""
    response = client.get("/team")

    assert response.status_code == 200
    assert b"Shiva Sagar Reddy Gaddam" in response.data
    assert b"Delina Kakugu" in response.data
    assert b"Julian Caballero Ubaque" in response.data


def test_checklist_page(client):
    """Confirm that the readiness checklist loads successfully."""
    response = client.get("/checklist")

    assert response.status_code == 200
    assert b"Cloud Migration Readiness Checklist" in response.data
    assert b"Readiness Activities" in response.data


def test_unknown_page_returns_404(client):
    """Confirm that an unknown route returns a 404 response."""
    response = client.get("/page-that-does-not-exist")

    assert response.status_code == 404


def test_health_endpoint(client):
    """Confirm that the health endpoint reports a healthy service."""
    response = client.get("/health")
    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "healthy"
    assert data["service"] == "CloudTrio"
