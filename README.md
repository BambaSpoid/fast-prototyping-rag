![Tests](https://github.com/BambaSpoid/fast-prototyping-rag/actions/workflows/python-tests.yml/badge.svg)
[![codecov](https://codecov.io/gh/BambaSpoid/fast-prototyping-rag/branch/main/graph/badge.svg?token=)](https://codecov.io/gh/BambaSpoid/fast-prototyping-rag)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Poetry](https://img.shields.io/badge/packaging-poetry-8c8c8c)
![License](https://img.shields.io/github/license/BambaSpoid/fast-prototyping-rag)

# 🚀 Fast Prototyping RAG – Telco Alarms

Ce projet est une **implémentation pratique du cours _Retrieval Augmented Generation (RAG)_ (Coursera)** appliquée à un **cas réel Télécom** : l’analyse et la recherche intelligente d’alarmes réseau (incidents, link down, site impacté, sévérité, etc.).

L’objectif est double :

1. **Comprendre en profondeur les concepts RAG** (retrieval, augmentation, génération).
2. **Mettre en place un projet professionnel** intégrant API, UI, tests, CI/CD et containerisation.

---

## 🎓 Contexte pédagogique

Ce projet accompagne le cours :
**Retrieval Augmented Generation (RAG)** – Coursera

Modules déjà couverts :

- ✅ Module 1 – RAG Overview
- ✅ Module 2 – Information Retrieval & Search Foundations

Chaque module est **immédiatement appliqué** dans ce repository.

---

## 🧠 Qu’est-ce que fait ce projet ?

Le système permet de :

- Rechercher des **incidents réseau Telco** dans Elasticsearch (BM25)
- Retourner les résultats bruts (mode _search_)
- Générer une **réponse en langage naturel** basée sur les incidents trouvés (mode _ask_)
- Utiliser un **LLM local (Ollama)** sans dépendance à OpenAI

Cas d’usage typique :

> _"Quels incidents site down à Kedougou ?"_

---

## 🏗️ Architecture (RAG simplifié)

```
Utilisateur
   ↓
UI (Streamlit)
   ↓ HTTP
API (FastAPI)
   ↓
Retrieval (Elasticsearch – BM25)
   ↓
Context (top-k incidents)
   ↓
Generator (Prompt enrichi)
   ↓
LLM (Ollama – llama3)
   ↓
Réponse en langage naturel
```

---

## 🧩 Composants du projet

### 🔍 Retrieval

- Recherche BM25 dans Elasticsearch
- Champs Telco pondérés (IncidentName, alarmname, site, région…)
- Résultats normalisés pour l’UI et le LLM

### ✍️ Generator

- Construction d’un **prompt enrichi** (query + contexte)
- Fallbacks si aucun incident trouvé
- Appel LLM via **Ollama (local)**

### 🌐 API (FastAPI)

- `GET /rag/search` → résultats bruts
- `GET /rag/ask` → réponse générée (RAG complet)

### 🖥️ UI (Streamlit)

- Interface simple pour tester le RAG
- Visualisation résultats + réponse

---

## 🧪 Tests

- Tests unitaires (retrieval, generator, config)
- Tests API
- Compatibles **local & GitHub Actions**

```bash
poetry run pytest
```

---

## ⚙️ Installation (local)

### Prérequis

- Python 3.12+
- Poetry
- Elasticsearch accessible
- Ollama installé

### Installation

```bash
poetry install
```

### Lancer l’API

```bash
poetry run uvicorn rag.api.main:app --reload
```

### Lancer l’UI

```bash
poetry run streamlit run src/rag/ui/app.py
```

---

## 🤖 LLM local avec Ollama

Exemple :

```bash
ollama run llama3
```

Le projet utilise l’API Ollama :

```http
POST http://localhost:11434/api/generate
```

---

## 🔐 Variables d’environnement

```env
ES_HOST=https://...
ES_USERNAME=...
ES_PASSWORD=...
ES_INDEX=.....
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3
```

---

## 🧭 Roadmap pédagogique

- [x] BM25 Retrieval
- [x] RAG sans embeddings
- [x] LLM local (Ollama)
- [x] Tests & CI GitHub Actions
- [ ] Embeddings & Vector Search
- [ ] Hybrid Search (BM25 + vecteurs)
- [ ] Reranking
- [ ] Docker & docker-compose
- [ ] Observabilité (logs, traces)

---

## 📌 Philosophie du projet

> **Ce repository est un laboratoire d’apprentissage**, pas seulement une démo.

Chaque fonctionnalité correspond à :

- un concept RAG du cours
- une pratique professionnelle (tests, CI, versioning)

---

## 👤 Auteur

**Bamba**

---
