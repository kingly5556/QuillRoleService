from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_chat_endpoint_end_to_end():
    payload = {"message": "Hello, AI!"}
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    assert "response" in response.json()
    assert isinstance(response.json()["response"], str)
    assert len(response.json()["response"]) > 0