import app as quiz_app


def test_evaluate_rejects_malformed_and_invalid_payloads():
    client = quiz_app.app.test_client()

    response = client.post("/evaluate", data="not json", content_type="application/json")
    assert response.status_code == 400
    assert response.get_json() == {"error": "A JSON object is required."}

    response = client.post("/evaluate", json={"question_id": "q1", "user_answer": 7})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Question ID and answer must be strings."}

    response = client.post("/evaluate", json={"question_id": "q1", "user_answer": " "})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Question ID and answer are required."}


def test_evaluate_passes_trimmed_answer_to_evaluator(monkeypatch):
    class FakeLLMClient:
        def evaluate_answer(self, **kwargs):
            assert kwargs["user_answer"] == "Family Share Bundle"
            return "Good answer."

    monkeypatch.setattr(quiz_app, "llm_client", FakeLLMClient())
    client = quiz_app.app.test_client()

    response = client.post(
        "/evaluate",
        json={"question_id": "q1", "user_answer": "  Family Share Bundle  "},
    )

    assert response.status_code == 200
    assert response.get_json()["evaluation"] == "Good answer."


def test_index_embeds_questions_as_safe_json():
    original_questions = quiz_app.quiz_questions
    quiz_app.quiz_questions = [
        {"id": "q1", "question": "</script><script>alert(1)</script>", "options": []}
    ]
    try:
        response = quiz_app.app.test_client().get("/")
    finally:
        quiz_app.quiz_questions = original_questions

    assert response.status_code == 200
    assert b"\\u003c/script\\u003e" in response.data
