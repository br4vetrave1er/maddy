import pytest
from fastapi.testclient import TestClient
from src.api.server import app

client = TestClient(app)

def test_health_check():
    """
    Test that the app starts and responds to health checks (if endpoint exists)
    or just checking importability.
    """
    # We don't have a /health endpoint yet, but we can try pinging /chat with empty payload
    # to see if it rejects it properly (422)
    response = client.post("/chat", json={})
    assert response.status_code == 422

# We can also mock the graph execution for a unit-like test
# but for now, this proves the app structure is valid.
