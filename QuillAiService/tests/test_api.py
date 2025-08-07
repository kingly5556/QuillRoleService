from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "message": "Service is running smoothly."
    }

def test_chat_with_ai(mock_get_chat_response):

    payload = {"message": "Hi there"}
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    assert response.json() == {"response": "Hello from AI"}
    assert "response" in response.json()
    assert isinstance(response.json()["response"], str)
    
def test_chat_with_empty_message(mock_get_chat_response):
    payload = {"message": ""}
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    assert "response" in response.json()
    assert response.json()["response"] == "Hello from AI"

def test_chat_with_long_message(mock_get_chat_response):
    payload = {"message": "a" * 1000}
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    assert "response" in response.json()
    assert response.json()["response"] == "Hello from AI"
    
def test_chat_with_error(monkeypatch):
    
    def mock_get_chat_response(msg):
        raise Exception("Mocked error")
    monkeypatch.setattr("routers.analys_rout.get_chat_response", mock_get_chat_response)
    
    payload = {"message": "Hi there"}
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 500