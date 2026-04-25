"""Rubric-Loader Agent — retrieves grading criteria via RAG, falls back to defaults."""
from __future__ import annotations

import time
from datetime import datetime, timezone

from config.settings import settings
from graph.state import RafidGraphState, TraceEvent

DEFAULT_RUBRIC = [
    {
        "criterion_name": "المحتوى والأفكار",
        "max_score": 10,
        "description": "عمق الأفكار ووضوح الحجج ومنطقيتها وتنوع الشواهد",
    },
    {
        "criterion_name": "التنظيم والبنية",
        "max_score": 10,
        "description": "المقدمة والخاتمة والتسلسل المنطقي وترابط الفقرات",
    },
    {
        "criterion_name": "اللغة والأسلوب",
        "max_score": 10,
        "description": "صحة القواعد النحوية والإملائية وجمال التعبير",
    },
    {
        "criterion_name": "الإبداع والتميز",
        "max_score": 5,
        "description": "الأصالة في المعالجة والإبداع في الأمثلة",
    },
    {
        "criterion_name": "الاتساق المنهجي",
        "max_score": 5,
        "description": "الالتزام بالموضوع وتوظيف المفاهيم المنهجية",
    },
]


def rubric_agent(state: RafidGraphState) -> dict:
    start = time.time()
    meta = state["metadata"]
    essay_snippet = (state.get("normalized_essay") or state["raw_essay"])[:400]

    rubric: list[dict] = []
    curriculum_context = ""
    source = "default"

    try:
        from rag.embeddings import Embedder
        from rag.vector_store import QdrantStore
        from rag.indexer import index_rubrics

        store = QdrantStore()
        # Auto-index on first run if collection is empty
        if store.count() == 0:
            index_rubrics()

        embedder = Embedder()
        query = f"{meta['grade_level']} {meta['task_type']} {meta['subject']} {essay_snippet}"
        vector = embedder.encode_single(query)
        results = store.search(vector, top_k=5)

        if results:
            for r in results:
                rubric.append(
                    {
                        "criterion_name": r.get("criterion_name", "معيار"),
                        "max_score": r.get("max_score", 10),
                        "description": r.get("text", ""),
                    }
                )
            curriculum_context = "\n".join(r.get("text", "") for r in results[:3])
            source = "rag"
    except Exception:
        pass

    if not rubric:
        rubric = DEFAULT_RUBRIC
        curriculum_context = "المعايير الافتراضية للمنهج السعودي"
        source = "default"

    duration_ms = int((time.time() - start) * 1000)
    trace: TraceEvent = {
        "agent": "Rubric-Loader",
        "action": f"Loaded {len(rubric)} criteria via {source.upper()}",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": duration_ms,
        "metadata": {"criteria_count": len(rubric), "source": source},
    }

    return {
        "rubric": rubric,
        "curriculum_context": curriculum_context,
        "agent_trace": state.get("agent_trace", []) + [trace],
    }
