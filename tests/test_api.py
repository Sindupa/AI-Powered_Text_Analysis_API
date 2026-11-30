import pytest
from app import create_app


@pytest.fixture
def client():

    app = create_app()

    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200

def test_analyze_endpoint(client):

    response = client.post(
        "/analyze",
        json={
            "text": "Artificial intelligence is changing the world."
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "sentiment" in data
    assert "keywords" in data
    assert "summary" in data

def test_analyze_empty_text(client):

    response = client.post(
        "/analyze",
        json={"text": ""}
    )

    assert response.status_code == 400