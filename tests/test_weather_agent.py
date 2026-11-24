import pytest

from get_weather import weather_agent


def test_create_weather_agent_uses_gemini(monkeypatch):
    captured = {}

    class FakeGemini:
        def __init__(self, **kwargs):
            captured["model"] = kwargs

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(weather_agent, "ChatGoogleGenerativeAI", FakeGemini)
    monkeypatch.setattr(
        weather_agent,
        "create_react_agent",
        lambda **kwargs: captured.update(agent=kwargs) or "compiled-agent",
    )

    result = weather_agent.create_weather_agent()

    assert result == "compiled-agent"
    assert captured["model"] == {
        "model": "gemini-3.8-flash",
        "temperature": 0,
        "google_api_key": "test-key",
        "request_timeout": 30,
        "retries": 1,
    }
    assert captured["agent"]["tools"] == [weather_agent.get_weather]


def test_create_weather_agent_requires_gemini_key(monkeypatch):
    monkeypatch.setattr(weather_agent, "load_dotenv", lambda: None)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="GEMINI_API_KEY is not set"):
        weather_agent.create_weather_agent()
