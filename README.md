# 🎓 Rafid (رافِد)

> **Multi-Agent AI Co-Pilot for Saudi Teachers**  
> Grading performance tasks at the speed of curiosity, with the dignity of pedagogy.

[![Hackathon](https://img.shields.io/badge/Built_for-Agenticthon_2026-blue)](https://agenticthon.sa)
[![Status](https://img.shields.io/badge/Status-MVP_in_Progress-yellow)]()
[![License](https://img.shields.io/badge/License-Hackathon_MVP-lightgrey)]()
[![Made for KSA](https://img.shields.io/badge/Made_for-Saudi_Education-green)]()

---

## 🎯 The One-Liner

**Rafid is a sovereign, multi-agent AI grading co-pilot that frees Saudi teachers from the manual grading burden of "performance tasks" — lab reports, projects, and complex assignments — while delivering Bloom's-aligned formative feedback to students in under 30 seconds.**

---

## 🚨 The Problem (Grounded in 2026 Reality, Not 2015 Assumptions)

### The Reality Check That Reshaped Our Product

We started with the wrong hypothesis: *"Saudi teachers drown in essay grading."*

We discovered, from the **Ministry of Education's 2025 Student Evaluation Regulations** (issued in Hijri 1447), that the reality is more urgent and more complex:

| Finding | Implication |
|---|---|
| **40% of every subject's grade** is now allocated to "Performance Tasks" (المهام الأدائية) | Manual grading burden has *shifted*, not disappeared |
| In some subjects (Social Studies, Islamic Studies), **100% of grading is manual** | No final MCQ exam to lean on |
| **62.1% of Saudi teachers** report grading volume as a major stress source (TALIS 2024) | **Ranked #4 globally** out of 55 countries |
| Madrasati platform auto-grades **only objective questions** (MCQ, T/F) | Performance tasks have **no AI assistance** today |
| Every high school student must submit a **Graduation Project** as a graduation requirement | A massive, untapped grading workload |

### The Technical Gap: Why GPT-4 Alone Doesn't Solve This

Generic LLMs fail in the Saudi educational context for **three non-negotiable reasons**:

1. **🔒 Compliance Barrier**: Saudi PDPL prohibits sending minors' data to non-sovereign servers
2. **📚 Knowledge Barrier**: Generic models don't know the Saudi curriculum's grading rubrics
3. **🌐 Arabic Barrier**: Morphological complexity, dialect mixing, and absent diacritics break English-trained models

> **Generic AI is a wrapper. Rafid is a system.**

---

## 💡 The Solution

Rafid is **not a chatbot**. Rafid is a **5-agent system** orchestrated via LangGraph, where each agent has a specialized role and an independent **Critic Agent** ensures grading neutrality.

### 🏗️ Architecture

```
                    ┌──────────────────────────────────┐
                    │      Student Submission           │
                    │   (Lab Report / Project / Task)   │
                    └───────────────┬───────────────────┘
                                    │
                                    ▼
            ┌───────────────────────────────────────────┐
            │  Agent 1: Parsing Agent                    │
            │  • Arabic text normalization                │
            │  • Diacritic handling                       │
            │  • Arabizi detection                        │
            └───────────────┬───────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────────────────┐
            │  Agent 2: Rubric-Loader Agent (RAG)        │
            │  • Retrieves Saudi curriculum standards     │
            │  • OpenAI embeddings → Qdrant               │
            │  • Returns task-specific rubric             │
            └───────────────┬───────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────────────────┐
            │  Agent 3: Scoring Agent                    │
            │  • Powered by GPT-4o (later: ALLaM)         │
            │  • Scores each criterion                    │
            │  • EVERY score has a quoted justification   │
            └───────────────┬───────────────────────────┘
                            │
                            ▼
        ┌───────────────────────────────────────────┐
        │  Agent 4: Critic Agent (THE DIFFERENTIATOR)│
        │  • Independent review (different model)     │
        │  • Detects scoring bias / hallucination     │
        │  • If disagreement > threshold:             │
        │    → escalates to Human Review              │
        └───────────────┬───────────────────────────┘
                        │
                        ▼
            ┌───────────────────────────────────────────┐
            │  Agent 5: Feedback Agent                   │
            │  • Bloom's Taxonomy-aligned                 │
            │  • Constructive Arabic feedback             │
            │  • NEVER reveals the model answer           │
            └───────────────┬───────────────────────────┘
                            │
                            ▼
                 ┌─────────────────────────┐
                 │ Teacher Dashboard       │
                 │ • Approve / Edit / Veto │
                 │ • Final say with teacher│
                 └─────────────────────────┘
```

### 🎭 The Five Agents

| Agent | Role | Why It Matters |
|---|---|---|
| **1. Parsing Agent** | Normalizes Arabic input (ة/ه, ي/ى, diacritics, Arabizi) | Ensures linguistic consistency before semantic analysis |
| **2. Rubric-Loader Agent** | Retrieves official Saudi curriculum rubrics via RAG | Grades by **Saudi standards**, not generic ones |
| **3. Scoring Agent** | Scores each criterion with **quoted justifications** | No score without evidence — full interpretability |
| **4. Critic Agent** ⭐ | Independent review with a different model | **Our differentiator** — catches bias and hallucinations |
| **5. Feedback Agent** | Generates Bloom's-aligned formative feedback | Tells students *where, why, and how to improve* — not the answer |

> **The Critic Agent is what separates Rafid from any "ChatGPT wrapper."**  
> Single-model graders hallucinate. Multi-agent systems with independent verification don't.

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| **Primary LLM** | OpenAI GPT-4o | Best Arabic reasoning, fast iteration for MVP |
| **Critic LLM** | OpenAI GPT-4o-mini | **Model diversity** = independent verification + 80% cost reduction |
| **Agent Orchestration** | LangGraph | Conditional control, audit trails (SDAIA requirement), low token consumption |
| **Vector Store** | Qdrant (local, Docker) | High-performance, on-prem, sovereign-ready |
| **Embeddings** | OpenAI text-embedding-3-small | Fast, accurate, no local model download required |
| **Backend** | FastAPI | Async, fast, OpenAPI native |
| **Demo UI** | Tailwind CSS + Vanilla JS | Fully custom RTL Arabic design — no framework constraints |
| **Arabic NLP** | pyarabic | Native Arabic morphological processing |

> **Production Note:** OpenAI is used for MVP velocity. Architecture supports drop-in replacement with **ALLaM** (SDAIA's sovereign Arabic LLM) by changing one line in `config/settings.py`. This is sovereignty-by-design.

---

## 🎯 What Rafid Targets (Priority Order)

Based on rigorous research grounded in Ministry of Education data:

### Priority #1: Lab Reports (Physics / Chemistry / Biology)

- **Pain Level**: ⭐⭐⭐⭐⭐
- **Volume**: ~8,000 reports/teacher/year (5 sections × 30 students × 54 reports)
- **Why First**: Standardized 7-section structure, fully digital on Madrasati, no Arabic competitor exists
- **Rubric**: 40 marks (matching MoE 2025 regulation)

### Priority #2: Graduation Projects (High School Pathways)

- **Pain Level**: ⭐⭐⭐⭐⭐
- **Volume**: Every high school student × 5 pathways × 40 project domains
- **Why Second**: Officially mandated by MoE, standardized 100-point rubric, no current solution

### Priority #3: Performance Tasks (All Subjects)

- **Pain Level**: ⭐⭐⭐⭐
- **Volume**: 40 marks × every subject × every term
- **Why Third**: Highly variable formats — needs intelligent classifier agent

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Docker Desktop (for Qdrant)
- OpenAI API key

### Installation

```bash
# 1) Clone the repository
git clone https://github.com/A-H01/Rafid.git
cd rafid

# 2) Create virtual environment
python -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate           # Windows

# 3) Install dependencies
pip install -r requirements.txt

# 4) Configure environment
cp .env.example .env
# Open .env and set OPENAI_API_KEY=sk-...

# 5) Start Qdrant locally
docker-compose up -d

# 6) Index rubrics into Qdrant (one-time, auto-runs on first grade too)
python -m rag.indexer

# 7) Launch the demo
uvicorn api.main:app --reload --port 8000
```

Open `http://localhost:8000` in your browser.

---

## 📁 Project Structure

```
rafid/
├── agents/                      # The five specialized agents
│   ├── parsing_agent.py         # Arabic text normalization (pyarabic)
│   ├── rubric_agent.py          # RAG-based rubric retrieval + default fallback
│   ├── scoring_agent.py         # GPT-4o criterion-by-criterion scoring
│   ├── critic_agent.py          # GPT-4o-mini independent verification ⭐
│   └── feedback_agent.py        # Bloom's-aligned constructive feedback
│
├── rag/                         # Retrieval-Augmented Generation
│   ├── vector_store.py          # Qdrant client wrapper
│   ├── embeddings.py            # OpenAI text-embedding-3-small wrapper
│   └── indexer.py               # Curriculum indexing pipeline
│
├── graph/                       # LangGraph orchestration
│   ├── state.py                 # Shared GraphState (TypedDict)
│   └── workflow.py              # Multi-agent workflow + conditional routing
│
├── config/                      # Configuration
│   └── settings.py              # Pydantic settings from .env
│
├── api/                         # FastAPI backend
│   └── main.py                  # REST endpoints + serves the UI
│
├── ui/                          # Frontend
│   ├── index.html               # Tailwind CSS + Vanilla JS (RTL Arabic)
│   └── preview.html             # Static design preview (open in browser)
│
├── data/                        # Curriculum & rubrics
│   ├── curriculum/              # MoE textbook excerpts
│   ├── rubrics/                 # Official grading rubrics (JSON)
│   │   └── arabic_writing_rubric.json
│   └── sample_essays/           # Test submissions
│
├── tests/                       # Unit & integration tests
│
├── requirements.txt
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 🧠 How to Build Rafid (For Claude Code Collaborators)

> **This section is the most important for AI coding assistants. Read it before generating any code.**

### Core Engineering Principles

1. **Build the demo first, then refine the engine.** Have a working end-to-end flow with mocked agent outputs by hour 6. Replace mocks with real agents one at a time.

2. **Every agent is a function, not a class hierarchy.** LangGraph nodes are stateless functions that read from and write to `RafidGraphState`. Don't over-engineer.

3. **Arabic-first means Arabic-tested.** Every prompt, every fixture, every test case must include real Arabic text. Don't develop in English then translate.

4. **The Critic Agent is sacred.** Never skip it, never simplify it. It's the single most important differentiator from a ChatGPT wrapper.

5. **Quoted justifications are mandatory.** No score is generated without a direct quote from the student's text. This is non-negotiable for interpretability.

6. **Teacher-in-the-loop, always.** Rafid suggests; the teacher decides. Never display a final grade to a student before teacher approval.

### Build Order (Current Status)

```
Phase 1: Foundation ✅ COMPLETE
├── ✅ Project scaffolding
├── ✅ requirements.txt + .env
├── ✅ Docker Qdrant up and running
├── ✅ GraphState defined (graph/state.py)
└── ✅ FastAPI + Tailwind UI serving end-to-end

Phase 2: RAG Pipeline ✅ COMPLETE
├── ✅ OpenAI text-embedding-3-small wrapper (rag/embeddings.py)
├── ✅ Qdrant collection + rubric indexed (rag/vector_store.py + indexer.py)
├── ✅ rubric_agent.py retrieves via RAG, falls back to defaults
└── ✅ Arabic writing rubric (data/rubrics/arabic_writing_rubric.json)

Phase 3: Core Agents ✅ COMPLETE
├── ✅ parsing_agent.py (pyarabic normalization)
├── ✅ scoring_agent.py (GPT-4o with JSON output + quoted justifications)
├── ✅ critic_agent.py (GPT-4o-mini, independent review, disagreement detection)
├── ✅ feedback_agent.py (Bloom's Taxonomy, no model answer)
└── ✅ All agents integrated into LangGraph

Phase 4: LangGraph Workflow ✅ COMPLETE
├── ✅ workflow.py wires all 5 agents
├── ✅ Conditional edge: critic disagreement → human review
├── ✅ Full flow: essay → scores → feedback (no mocks)
└── ✅ Agent trace visible in UI (DIFFERENTIATOR)

Phase 5: Polish 🔄 IN PROGRESS
├── ⬜ 5-10 real test submissions
├── ⬜ Edge case handling (very short essays, non-Arabic input)
├── ⬜ Backup demo video recorded
└── ⬜ Pitch refinement
```

### Critical Implementation Notes

#### LangGraph State Design

```python
# graph/state.py - The single source of truth
class RafidGraphState(TypedDict, total=False):
    raw_essay: str
    metadata: EssayMetadata
    normalized_essay: Optional[str]
    rubric: Optional[List[Dict[str, Any]]]
    primary_scores: Optional[List[CriterionScore]]
    primary_total: Optional[float]
    critic_scores: Optional[List[CriterionScore]]
    critic_total: Optional[float]
    disagreement_score: Optional[float]
    needs_human_review: bool
    final_feedback: Optional[str]
    next_steps: Optional[List[str]]
    agent_trace: List[TraceEvent]   # powers the visual trace
```

#### Conditional Edge for Critic

```python
# graph/workflow.py
def _route_after_critic(state: RafidGraphState) -> str:
    return "human_review" if state.get("needs_human_review") else "feedback"

graph.add_conditional_edges(
    "critic", _route_after_critic,
    {"human_review": "human_review", "feedback": "feedback"}
)
```

#### Arabic Prompt Template (Use Arabic, Not Translated English)

```python
SCORING_PROMPT_AR = """أنت معلم خبير في {subject}، تُقيّم {task_type} لطالب {grade_level}.

**نص الطالب:**
{essay_text}

**معايير التقييم (من المنهج السعودي):**
{rubric}

**قواعد إلزامية:**
1. لكل معيار، استخرج اقتباساً مباشراً من نص الطالب يُبرّر الدرجة
2. لا تُعطِ أي درجة دون اقتباس
3. كن موضوعياً — لا تتساهل ولا تُفرط في القسوة
4. اكتب ملاحظة بنّاءة قصيرة لكل معيار

أعد النتيجة بصيغة JSON منظمة.
"""
```

---

## 🎯 What Sets Rafid Apart

| Feature | ChatGPT Wrapper | Rafid |
|---|---|---|
| Single-model dependency | ✅ | ❌ (2+ models for verification) |
| Quoted justifications | ❌ | ✅ (every score) |
| Saudi curriculum alignment | ❌ | ✅ (RAG over MoE rubrics) |
| Bias detection | ❌ | ✅ (Critic Agent) |
| Auto-escalation to human | ❌ | ✅ (when disagreement > threshold) |
| Bloom's pedagogy | ❌ | ✅ (Feedback Agent) |
| Refuses to give the answer | ❌ | ✅ (preserves teacher's role) |
| Sovereign by design (PDPL/SDAIA-ready) | ❌ | ✅ |
| Audit trail (compliance) | ❌ | ✅ (LangGraph agent trace) |

---

## 📊 Success Metrics (KPIs)

| Metric | Target | Why |
|---|---|---|
| **Quadratic Weighted Kappa (QWK)** | ≥ 0.75 | Research-validated benchmark for agreement with human graders |
| **Time to grade** | < 30 sec / submission | 5-10× faster than manual grading |
| **Human review trigger rate** | 10-15% | High enough for safety, low enough for value |
| **Quote attribution rate** | 100% | Every score must have evidence |
| **Teacher acceptance rate** | > 80% | Measured via "Approve" button clicks |

---

## 🛡️ Compliance & Sovereignty

Rafid is designed from day one to comply with Saudi regulations:

- **PDPL (Personal Data Protection Law)**: Minor data stays sovereign
- **SDAIA AI Ethics Principles**: Human-in-the-loop, explainability, auditability
- **NELC eLearning Standards**: Compatible with Madrasati integration via LTI 1.3
- **Watermarking**: All AI-generated feedback is labeled as such

---

## 🗺️ Roadmap

### MVP (Hackathon — 48 hours)
- [x] Multi-agent architecture (5 agents)
- [x] LangGraph orchestration with conditional routing
- [x] OpenAI embeddings + Qdrant RAG pipeline
- [x] FastAPI backend + Tailwind RTL UI
- [x] Visual Agent Trace (differentiating feature)
- [ ] Lab report grading (Chemistry, Grade 11)
- [ ] Demo video backup

### V1.0 (Post-Hackathon, 3 months)
- [ ] ALLaM integration (replace OpenAI)
- [ ] LTI 1.3 plugin for Madrasati
- [ ] Coverage: Physics, Chemistry, Biology lab reports
- [ ] Pilot in 2-3 private schools

### V2.0 (6 months)
- [ ] Graduation Project grading (5 pathways)
- [ ] Performance Task classifier (all subjects)
- [ ] Mobile teacher app
- [ ] Closed feedback loop (teacher edits → fine-tuning data)

### V3.0 (12 months)
- [ ] Arabic handwriting OCR for math/science
- [ ] Cross-subject analytics dashboard
- [ ] Ministry of Education partnership

---

## 📚 Research Foundation

This project is built on **rigorous research, not assumptions**.

- The Ministry of Education's 2025 Student Evaluation Regulation
- OECD TALIS 2024 data on Saudi teacher pain points
- Competitive landscape of Arabic auto-grading research
- The reality check that reshaped our product strategy

> **We did the homework before we wrote the code.**

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-agent`)
3. Commit your changes (`git commit -m 'Add amazing agent'`)
4. Push to the branch (`git push origin feature/amazing-agent`)
5. Open a Pull Request

---

## 📜 License

Hackathon MVP — for research and educational use during Agenticthon 2026.  
Production licensing TBD post-hackathon.

---

## 🙏 Acknowledgments

- **Ministry of Education, Saudi Arabia** — for the 2025 Student Evaluation Regulation that grounded our product
- **SDAIA** — for ALLaM and the AI Ethics framework
- **OECD** — for TALIS 2024 data
- **The Saudi teacher** — who inspired everything we built

---

## 📞 Team Rafid

Built with ☕ and 🇸🇦 pride during Agenticthon 2026.

> **"رافِد"** is the small river that feeds the great one.  
> We don't replace teachers. We feed them what they need to flourish.

---

## 🚀 For Claude Code: Final Build Instruction

When generating code for this project, remember:

```
✅ Arabic-first, always
✅ Multi-agent, never monolithic
✅ Quoted justifications, no exceptions
✅ Teacher-in-the-loop, by design
✅ Sovereign-ready architecture
✅ Build the demo first, refine after
✅ Test with REAL Arabic text, not translations
✅ The Critic Agent is non-negotiable
```

**Now, let's build something that actually serves the Saudi teacher.**
