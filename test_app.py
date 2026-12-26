import os
from fastapi.testclient import TestClient

os.environ["APP_PASSWORD"] = "test-password"

from app import create_app


client = TestClient(create_app())


def test_page_requires_password():
    response = client.get("/")

    assert response.status_code == 401
    assert response.headers["www-authenticate"] == 'Basic realm="ClipMaster"'


def test_page_accepts_app_password():
    response = client.get("/", auth=("clipmaster", "test-password"))

    assert response.status_code == 200
    assert "ClipMaster" in response.text
