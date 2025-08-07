from services.analysService import get_chat_response

def test_get_chat_response_integration():
    user_message = "Hello, AI!"
    response = get_chat_response(user_message)
    print(f"Response from AI: {response}")
    assert isinstance(response, str)
    assert len(response) > 0