from types import SimpleNamespace

import llm_client
from llm_client import LLMClient


def test_evaluate_answer_uses_current_openai_client(monkeypatch):
    calls = {}

    class FakeOpenAI:
        def __init__(self, api_key):
            calls["api_key"] = api_key
            self.chat = SimpleNamespace(
                completions=SimpleNamespace(create=self.create_completion)
            )

        @staticmethod
        def create_completion(**kwargs):
            calls["request"] = kwargs
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content="  Good work.  "))]
            )

    monkeypatch.setattr(llm_client, "OPENAI_API_KEY", "test-key")
    monkeypatch.setattr(llm_client, "OpenAI", FakeOpenAI)

    result = LLMClient(model="test-model").evaluate_answer(
        question="Which plan supports roaming?",
        user_answer="International Roaming Pack",
        correct_answer="International Roaming Pack",
        explanation="It includes international roaming.",
        context="Reduced roaming fees and local data access.",
    )

    assert result == "Good work."
    assert calls["api_key"] == "test-key"
    assert calls["request"]["model"] == "test-model"


def test_evaluate_answer_falls_back_without_api_key(monkeypatch):
    monkeypatch.setattr(llm_client, "OPENAI_API_KEY", None)
    client = LLMClient()

    result = client.evaluate_answer(
        question="Which plan supports roaming?",
        user_answer="International Roaming Pack",
        correct_answer="International Roaming Pack",
        explanation="It includes international roaming.",
        context="Reduced roaming fees and local data access.",
    )

    assert "Score: 90/100" in result
    assert "International Roaming Pack" in result
