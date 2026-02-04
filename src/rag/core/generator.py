from __future__ import annotations

from typing import Dict, List
import os
import requests


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.2"))
TOP_P = float(os.getenv("LLM_TOP_P", "0.9"))
TOP_K = int(os.getenv("LLM_TOP_K", "40"))
MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "350"))


def _format_incidents(incidents: List[Dict]) -> str:
    lines = []
    for i, inc in enumerate(incidents, start=1):
        when = inc.get("when") or "N/A"
        site = inc.get("site") or "N/A"
        sev = inc.get("severity") or "N/A"
        score = inc.get("score")
        text = (inc.get("text") or "").strip().replace("\n", " ")

        score_str = f"{score:.2f}" if isinstance(score, (int, float)) else "N/A"
        lines.append(
            f"{i}. when={when} | site={site} | severity={sev} | score={score_str}\n"
            f"   text={text}"
        )
    return "\n".join(lines)


def build_augmented_prompt(query: str, incidents: List[Dict]) -> str:
    context_block = _format_incidents(incidents)

    system_rules = (
        "Tu es un analyste NOC/Radio (Telco) senior.\n"
        "Tu réponds en FRANÇAIS, de façon claire et structurée.\n"
        "RÈGLES STRICTES:\n"
        "- Utilise UNIQUEMENT les informations présentes dans le CONTEXTE.\n"
        "- N'invente JAMAIS de sites, dates, causes, actions ou impacts.\n"
        '- Si le contexte est insuffisant, dis: "Je n’ai pas assez d’informations dans le contexte." '
        "et pose 1 à 2 questions maximum.\n"
        "- Quand c'est possible, cite les éléments concrets (site, date/heure, sévérité) tirés du contexte.\n"
        "- Sois concis: 6 à 12 lignes maximum.\n"
    )

    user_task = (
        f"QUESTION UTILISATEUR:\n{query}\n\n"
        f"CONTEXTE (incidents récupérés):\n{context_block}\n\n"
        "TÂCHE:\n"
        "1) Résume la situation (sites/zones, sévérité, timing).\n"
        "2) Donne 1-3 hypothèses plausibles UNIQUEMENT si elles sont supportées par le contexte.\n"
        "3) Propose 2-4 actions de vérification (checklist) adaptées.\n"
        '4) Si le contexte ne contient pas assez d\'info, applique la règle "pas assez d’informations".\n'
    )

    return system_rules + "\n" + user_task


def call_ollama(prompt: str) -> str:
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/generate"
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": TEMPERATURE,
            "top_p": TOP_P,
            "top_k": TOP_K,
            "num_predict": MAX_TOKENS,
        },
    }
    r = requests.post(url, json=payload, timeout=60)
    r.raise_for_status()
    return (r.json().get("response") or "").strip()


def ollama_chat(model: str, messages: list[dict]) -> str:
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/chat"
    response = requests.post(
        url, json={"model": model, "messages": messages, "stream": False}, timeout=60
    )
    if response.status_code != 200:
        raise RuntimeError(f"Ollama {response.status_code}: {response.text}")
    data = response.json()
    return data["message"]["content"].strip()


def generate_answer(
    query: str, incidents: list[dict], model: str = OLLAMA_MODEL
) -> str:
    if not incidents:
        return "Je n’ai pas assez d’informations dans le contexte (aucun incident trouvé) pour répondre."

    prompt = build_augmented_prompt(query, incidents)

    try:
        return ollama_chat(
            model=model,
            messages=[
                {"role": "system", "content": "Tu es un expert réseau et supervision."},
                {"role": "user", "content": prompt},
            ],
        )
    except Exception as e:
        return f"(⚠️ Erreur locale) Impossible d'appeler Ollama : {e}"
