from rag.core import generator


def test_summarize_incidents_empty_list():
    query = "Incident RN7"
    incidents = []

    result = generator.generate_answer(query, incidents)

    assert isinstance(result, str)
    assert "pas assez d’informations" in result.lower()


def test_summarize_incidents_valid_input(monkeypatch):
    query = "Incident RN7"
    incidents = [
        {
            "score": 12.0,
            "when": "2025-07-02T23:07:44",
            "site": "SITE-RN7-L",
            "severity": "Major",
            "text": "S1ap Link Down | Incident à Kedougou",
        },
        {
            "score": 8.5,
            "when": "2025-07-03T14:12:00",
            "site": "SITE-RN7-R",
            "severity": "Minor",
            "text": "Déconnexion intermittente | Tambacounda",
        },
    ]

    def fake_ollama_chat(model: str, messages: list[dict]) -> str:
        prompt = messages[-1]["content"]
        assert "QUESTION UTILISATEUR" in prompt
        assert "CONTEXTE" in prompt
        assert "SITE-RN7-L" in prompt
        return "Résumé: incidents RN7 détectés à Kedougou. Actions: vérifier S1AP."

    monkeypatch.setattr(generator, "ollama_chat", fake_ollama_chat)

    result = generator.generate_answer(query, incidents)

    assert isinstance(result, str)
    assert len(result.strip()) > 0
    assert any(k in result.lower() for k in ["rn7", "kedougou", "s1ap", "incident"])


def test_llm_call_failure_returns_fallback(monkeypatch):
    query = "Incident RN7"
    incidents = [
        {
            "score": 12.0,
            "when": "2025-07-02T23:07:44",
            "site": "SITE-RN7-L",
            "severity": "Major",
            "text": "S1ap Link Down | Incident à Kedougou",
        }
    ]

    def boom(*_args, **_kwargs):
        raise RuntimeError("ollama down")

    monkeypatch.setattr(generator, "ollama_chat", boom)

    result = generator.generate_answer(query, incidents)

    assert "impossible d'appeler ollama" in result.lower()
