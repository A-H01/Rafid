"""Scoring Agent — scores the essay against each rubric criterion with justified quotes."""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone

from openai import OpenAI

from config.settings import settings
from graph.state import CriterionScore, RafidGraphState, TraceEvent


def scoring_agent(state: RafidGraphState) -> dict:
    start = time.time()
    client = OpenAI(api_key=settings.openai_api_key)
    essay = state.get("normalized_essay") or state["raw_essay"]
    rubric = state["rubric"]

    criteria_text = "\n".join(
        f"- {c['criterion_name']} (أقصى درجة: {c['max_score']}): {c.get('description', '')}"
        for c in rubric
    )

    prompt = f"""أنت مُصحِّح أكاديمي متخصص في تقييم مقالات الطلاب باللغة العربية وفق المنهج السعودي.

**المقال:**
{essay}

**معايير التقييم:**
{criteria_text}

قيّم المقال وفق كل معيار بدقة وموضوعية. لكل معيار أعطِ:
1. الدرجة (رقم من 0 حتى الحد الأقصى)
2. اقتباسًا مباشرًا من المقال يبرر الدرجة (حرفياً من النص)
3. ملاحظة بنّاءة قصيرة للطالب

أعد النتيجة بصيغة JSON فقط (بدون أي نص خارج JSON):
{{
  "scores": [
    {{
      "criterion_name": "اسم المعيار بالضبط",
      "score": 0.0,
      "max_score": 0.0,
      "justification": "اقتباس حرفي من المقال",
      "feedback": "ملاحظة بنّاءة للطالب"
    }}
  ]
}}"""

    response = client.chat.completions.create(
        model=settings.openai_model_primary,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.2,
    )

    data = json.loads(response.choices[0].message.content)
    scores: list[CriterionScore] = data.get("scores", [])

    rubric_map = {c["criterion_name"]: c["max_score"] for c in rubric}
    for s in scores:
        s["max_score"] = rubric_map.get(s["criterion_name"], s.get("max_score", 10))

    total = round(sum(s["score"] for s in scores), 2)

    duration_ms = int((time.time() - start) * 1000)
    trace: TraceEvent = {
        "agent": "Scoring",
        "action": f"Scored {len(scores)} criteria — total: {total:.1f}",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": duration_ms,
        "metadata": {"total": total, "criteria_count": len(scores)},
    }

    return {
        "primary_scores": scores,
        "primary_total": total,
        "agent_trace": state.get("agent_trace", []) + [trace],
    }
