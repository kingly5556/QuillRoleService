import pytest

@pytest.fixture
def mock_get_chat_response(monkeypatch):
    def mock_function(msg):
        return "Hello from AI"
    monkeypatch.setattr("routers.analys_rout.get_chat_response", mock_function)