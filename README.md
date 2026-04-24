# Rafid — رافِد

> Multi-Agent Arabic Essay Grading System

An MVP project for the **Agenticthon** hackathon. Rafid uses a Multi-Agent architecture powered by LangGraph to evaluate student essays aligned with the Saudi curriculum, delivering pedagogical feedback based on Bloom's Taxonomy.

---

## Why "Rafid"?

Teachers need a partner that grades quickly, accurately, and fairly. Rafid is not just a ChatGPT wrapper — it is a system of **five specialized agents**, each responsible for a distinct part of the grading process, backed by an independent **Critic Agent** to ensure neutrality and an **automatic escalation to human review** whenever there is a significant disagreement.

---

## Architecture (Overview)

```
┌─────────────┐   ┌──────────────┐   ┌──────────────┐
│   Parsing   │──▶│ Rubric-Loader│──▶│   Scoring    │
│ (normalize) │   │    (RAG)     │   │  (evaluate)  │
└─────────────┘   └──────────────┘   └──────┬───────┘
                                             │
                          ┌──────────────────┘
                          ▼
                  ┌──────────────┐      major disagreement
                  │    Critic    │──────────────────────▶ Human Review
                  │   (review)   │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
                  │   Feedback   │
                  │(constructive)│
                  └──────────────┘
```

### The Five Agents

1. **Parsing Agent** — Normalizes Arabic text (ة/ه, ي/ى, diacritics, Arabizi).
2. **Rubric-Loader Agent** — Retrieves curriculum grading criteria via RAG.
3. **Scoring Agent** — Scores each criterion with a **justified quote** from the student's text.
4. **Critic Agent** — Independent review to detect scoring bias (leniency or harshness).
5. **Feedback Agent** — Constructive feedback aligned with Bloom's Taxonomy, without revealing a model answer.

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Primary LLM | OpenAI `gpt-4o` |
| Critic LLM | OpenAI `gpt-4o-mini` (model diversity) |
| Agent Orchestration | LangGraph |
| Vector Store | Qdrant (local via Docker) |
| Embeddings | BGE-M3 (multilingual, strong Arabic support) |
| Backend | FastAPI |
| Demo UI | Streamlit |
| Arabic NLP | pyarabic |

> **Note:** In production, OpenAI can be swapped for **ALLaM** by changing a single line in `config/settings.py`. The architecture is designed for this.

---

## Quick Start

```bash
# 1) Environment
python -m venv .venv
source .venv/bin/activate          # Linux/Mac
# .venv\Scripts\activate           # Windows

# 2) Dependencies
pip install -r requirements.txt

# 3) Environment variables
cp .env.example .env
# Open .env and fill in OPENAI_API_KEY

# 4) Local Qdrant
docker-compose up -d

# 5) Demo UI
streamlit run ui/app.py
```

---

## Project Structure

```
rafid/
├── agents/              # The five agents
│   ├── parsing_agent.py
│   ├── rubric_agent.py
│   ├── scoring_agent.py
│   ├── critic_agent.py
│   └── feedback_agent.py
├── rag/                 # Retrieval layer
│   ├── vector_store.py
│   ├── embeddings.py
│   └── indexer.py
├── graph/               # LangGraph orchestration
│   ├── state.py         # GraphState
│   └── workflow.py      # Graph construction
├── config/              # Settings
│   └── settings.py
├── api/                 # FastAPI
│   └── main.py
├── ui/                  # Streamlit
│   └── app.py
├── data/                # Curriculum data and rubrics
│   ├── curriculum/
│   ├── rubrics/
│   └── sample_essays/
├── tests/
├── requirements.txt
├── docker-compose.yml
└── .env.example
```

---

## 48-Hour Roadmap

| Hours | Task |
|-------|------|
| 0–2   | Environment setup + project structure ✅ |
| 2–6   | RAG pipeline + indexing a sample rubric |
| 6–12  | Build all five agents (individually) |
| 12–18 | Wire agents together via LangGraph |
| 18–24 | Streamlit UI polish |
| 24–32 | Visual Agent Trace (differentiating feature) |
| 32–40 | Testing on real essays |
| 40–48 | Demo refinement + backup video |

---

## What Sets Rafid Apart from a "ChatGPT Wrapper"

- **Independent Critic Agent** running a different model → neutrality and diversity.
- **Justified quotes** for every score → full interpretability.
- **Automatic Human-in-the-Loop** on disagreement → educational safety.
- **RAG over the Saudi curriculum** → genuine curricular alignment.
- **Feedback without model answers** → preserves the teacher's role.

---

## License

Hackathon MVP — for research and educational use.
