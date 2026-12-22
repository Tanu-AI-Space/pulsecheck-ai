from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Welcome to PulseCheck AI API!"
    assert data["status"] == "healthy"
    assert data["version"] == "0.1.0"
    assert data["docs"] == "/docs"

def test_health_endpoint():
    response = client.get("/health/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"]== "healthy"
    assert data["service"] == "PulseCheck AI"


def test_api_documentation_available():
    response = client.get("/docs")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Swagger UI" in response.text

def test_openapi_schema_available():
    response = client.get("/openapi.json")

    assert response.status_code == 200

    data = response.json()

    assert data["info"]["title"] == "PulseCheck AI"
    assert "/health/" in data["paths"]