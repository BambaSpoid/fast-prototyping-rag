from rag.core.generator import generate_answer

query = "site down kedougou"
incidents = [
    {
        "score": 12.0,
        "when": "2025-07-02T23:07:44",
        "site": "SITE-RN7-L",
        "severity": "Major",
        "text": "S1ap Link Down | Incident à Kedougou",
    }
]

print(generate_answer(query, incidents))
