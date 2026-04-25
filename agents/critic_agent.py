"""Critic Agent — independent review with a different model to detect scoring bias."""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone

from openai import OpenAI

from config.settings import settings
from graph.state import CriterionScore, RafidGraphState, TraceEvent


def critic_agent(state: RafidGraphState) -> dict:
    start = time.time()
    client = OpenAI(api_key=settings.openai_api_key)
    essay = state.get("normalized_essay") or state["raw_essay"]
    rubric = state["rubric"]
    primary_scores: list[CriterionScore] = state["primary_scores"]
    threshold = settings.critic_disagreement_threshold

    criteria_text = "\n".join(
        f"- {c['criterion_name']} (أقصى درجة: {c['max_score']}): {c.get('description', '')}"
        for c in rubric
    )
    primary_summary = "\n".join(
        f"- {s['criterion_name']}: {s['score']}/{s['max_score']}"
        for s in primary_scores
    )

    prompt = f"""أنت مراجع أكاديمي مستقل ومحايد. مهمتك اكتشاف التحيز (التساهل أو القسوة) في تقييم مقالات الطلاب.

**المقال:**
{essay}

**معايير التقييم:**
{criteria_text}

**التقييم الأولي (للمراجعة فقط — لا تتأثر به بالضرورة):**
{primary_summary}

قيّم المقال بشكل مستقل لكل معيار. كن موضوعياً وناقداً.

أعد النتيجة بصيغة JSON فقط:
{{
  "scores": [
    {{
      "criterion_name": "اسم المعيار بالضبط",
      "score": 0.0,
      "max_score": 0.0,
      "justification": "مبرر مستقل من النص",
      "feedback": "تعليق الناقد"
    }}
  ]
}}"""

    response = client.chat.completions.create(
        model=settings.openai_model_critic,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.4,
    )

    data = json.loads(response.choices[0].message.content)
    critic_scores: list[CriterionScore] = data.get("scores", [])

    rubric_map = {c["criterion_name"]: c["max_score"] for c in rubric}
    for s in critic_scores:
        s["max_score"] = rubric_map.get(s["criterion_name"], s.get("max_score", 10))

    primary_map = {s["criterion_name"]: s["score"] for s in primary_scores}
    critic_map = {s["criterion_name"]: s["score"] for s in critic_scores}
    all_keys = set(primary_map) | set(critic_map)

    disagreements = [abs(primary_map.get(k, 0) - critic_map.get(k, 0)) for k in all_keys]
    max_disagreement = round(max(disagreements) if disagreements else 0.0, 2)
    critic_total = round(sum(s["score"] for s in critic_scores), 2)
    needs_human = max_disagreement > threshold

    duration_ms = int((time.time() - start) * 1000)
    trace: TraceEvent = {
        "agent": "Critic",
        "action": (
            f"Max disagreement: {max_disagreement:.1f} pts"
            + (" → Human Review ⚠️" if needs_human else " → OK ✓")
        ),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": duration_ms,
        "metadata": {
            "max_disagreement": max_disagreement,
            "needs_human_review": needs_human,
            "critic_total": critic_total,
        },
    }

    return {
        "critic_scores": critic_scores,
        "critic_total": critic_total,
        "disagreement_score": max_disagreement,
        "needs_human_review": needs_human,
        "agent_trace": state.get("agent_trace", []) + [trace],
    }
