
from app import StudyBuddy
from unittest.mock import patch
from ollama import ResponseError
import httpx

def test_initial_conversation_history():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    assert len(buddy.messages) == 1
    assert buddy.messages[0]["role"] == "system"
    assert buddy.messages[0]["content"] == "You are a helpful tutor."



def test_reset_conversation():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    buddy.messages.append({
        "role": "user",
        "content": "Explain Python classes"
    })

    buddy.messages.append({
        "role": "assistant",
        "content": "A class is a blueprint."
    })

    assert len(buddy.messages) == 3

    buddy.reset()

    assert len(buddy.messages) == 1
    assert buddy.messages[0]["role"] == "system"





def test_ask_uses_llm():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    with patch("app.chat") as mock_chat:
        mock_chat.return_value.message.content = "A class is a blueprint."
        mock_chat.return_value.message.tool_calls = None

        answer = buddy.ask("Explain Python classes")

        assert answer == "A class is a blueprint."
        mock_chat.assert_called_once()



def test_calculator_skips_llm():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    with patch("app.chat") as mock_chat:
        answer = buddy.ask("What is 10 plus 20?")

        assert answer == "The calculator result is 30.0"
        mock_chat.assert_not_called()

def test_calculator_saves_history():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    answer = buddy.ask("What is 10 plus 20?")

    assert len(buddy.messages) == 3

    assert buddy.messages[1]["role"] == "user"
    assert buddy.messages[1]["content"] == "What is 10 plus 20?"

    assert buddy.messages[2]["role"] == "assistant"
    assert buddy.messages[2]["content"] == answer



def test_llm_saves_conversation_history():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    with patch("app.chat") as mock_chat:
        mock_chat.return_value.message.content = "A class is a blueprint."
        mock_chat.return_value.message.tool_calls = None

        answer = buddy.ask("Explain Python classes")

    assert answer == "A class is a blueprint."

    assert len(buddy.messages) == 3

    assert buddy.messages[1]["role"] == "user"
    assert buddy.messages[1]["content"] == "Explain Python classes"

    assert buddy.messages[2]["role"] == "assistant"
    assert buddy.messages[2]["content"] == answer



def test_llm_error_handling():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    with patch("app.chat") as mock_chat:
        mock_chat.side_effect = ResponseError(
            "Model not found",
            status_code=404
        )

        answer = buddy.ask("Explain Python classes")

    assert "Model not found" in answer
    assert len(buddy.messages) == 1



def test_llm_connection_error():
    buddy = StudyBuddy(
        model="llama3.2:3b",
        system_prompt="You are a helpful tutor."
    )

    with patch("app.chat") as mock_chat:
        mock_chat.side_effect = httpx.ConnectError(
            "Cannot connect to Ollama"
        )

        answer = buddy.ask("Explain Python classes")

    assert "Cannot connect to Ollama" in answer
    assert len(buddy.messages) == 1
