"""Проверки HTTP-контракта."""
from app import create_app


def test_health():
    response = create_app().test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index():
    response = create_app().test_client().get("/")
    assert response.status_code == 200
    body = response.get_json()
    assert body["service"] == "devops-ci-app"
    assert body["status"] == "running"
    assert body["version"] == "1.1.0-Lebedeva"
