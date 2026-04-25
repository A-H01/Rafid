"""Feedback Agent — constructive pedagogical feedback aligned with Bloom's Taxonomy."""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone

from openai import OpenAI

from config.settings import settings
from graph.state import RafidGraphState, TraceEvent


def feedback_agent(state: RafidGraphState) -> dict:
    start = time.time()
    client = OpenAI(api_key=settings.openai_api_key)
    essay = (state.get("normalized_essay") or state["raw_essay"])[:1200]
    primary_scores = state["primary_scores"]
    critic_scores = state.get("critic_scores") or []

    scores_text = "\n".join(
        f"- {s['criterion_name']}: {s['score']}/{s['max_score']} — {s['feedback']}"
        for s in primary_scores
    )
    critic_map = {s["criterion_name"]: s["score"] for s in critic_scores}
    avg_scores_text = "\n".join(
        f"- {s['criterion_name']}: متوسط {(s['score'] + critic_map.get(s['criterion_name'], s['score'])) / 2:.1f}/{s['max_score']}"
        for s in primary_scores
    )

    prompt = f"""أنت معلم لغة عربية خبير ومتفهّم. اكتب تغذية راجعة تربوية بنّاءة لطالب في المرحلة الثانوية.

**مقتطف من مقال الطالب:**
{essay}

**نتائج التقييم:**
{avg_scores_text}

**ملاحظات المُصحِّحين:**
{scores_text}

**تعليمات صارمة:**
1. ابدأ بنقطة قوة حقيقية وملموسة من المقال
2. وظّف مستويات تصنيف بلوم: من التذكر والفهم إلى التحليل والتركيب
3. لا تُعطِ الإجابة النموذجية أبداً — وجّه الطالب ليكتشف بنفسه
4. اجعل كل ملاحظة مرتبطة بجزء محدد من المقال
5. النبرة: محترمة، مشجعة، عربية فصيحة واضحة
6. الحجم: 150-250 كلمة

اختتم بـ3 خطوات عملية قصيرة وقابلة للتنفيذ.

أعد النتيجة بصيغة JSON فقط:
{{
  "feedback": "نص التغذية الراجعة الكاملة",
  "next_steps": ["خطوة 1", "خطوة 2", "خطوة 3"]
}}"""

    response = client.chat.completions.create(
        model=settings.openai_model_primary,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.6,
    )

    data = json.loads(response.choices[0].message.content)
    feedback_text: str = data.get("feedback", "")
    next_steps: list[str] = data.get("next_steps", [])

    duration_ms = int((time.time() - start) * 1000)
    trace: TraceEvent = {
        "agent": "Feedback",
        "action": f"Generated {len(feedback_text.split())} word feedback + {len(next_steps)} steps",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": duration_ms,
        "metadata": {"word_count": len(feedback_text.split()), "steps": len(next_steps)},
    }

    return {
        "final_feedback": feedback_text,
        "next_steps": next_steps,
        "agent_trace": state.get("agent_trace", []) + [trace],
    }
