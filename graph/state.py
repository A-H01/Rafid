"""
GraphState — الحالة المشتركة بين جميع الوكلاء في LangGraph.

تُمرَّر عبر الـ Graph من وكيل إلى آخر وتتراكم.
كل وكيل يقرأ ما يحتاج ويكتب ما ينتج.

ملاحظة تصميمية:
--------------
الحقول الاختيارية (``Optional``) تبدأ ``None`` ويملؤها الوكيل المسؤول
عنها. حقل ``agent_trace`` يُستخدم لعرض مسار التنفيذ في الديمو
(نقطة تميّز مرئية).
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, TypedDict


# =========================================================
#  Types مساعدة
# =========================================================


class EssayMetadata(TypedDict):
    """بيانات السياق الخاصة بالمقال الواحد."""

    student_id: str
    grade_level: str  # مثال: "ثانوي-2"
    subject: str  # مثال: "اللغة العربية"
    task_type: str  # مثال: "مقال حجاجي"
    word_count: int


class CriterionScore(TypedDict):
    """درجة معيار واحد مع الاقتباس المُبرّر."""

    criterion_name: str  # مثال: "تماسك الأفكار"
    score: float
    max_score: float
    justification: str  # اقتباس مباشر من نص الطالب
    feedback: str  # ملاحظة بنّاءة قصيرة


class TraceEvent(TypedDict):
    """حدث واحد في مسار تنفيذ الوكلاء."""

    agent: str
    action: str
    timestamp: str
    duration_ms: Optional[int]
    metadata: Dict[str, Any]


# =========================================================
#  الحالة الرئيسية للـ Graph
# =========================================================


class RafidGraphState(TypedDict, total=False):
    """
    الحالة المشتركة بين جميع الوكلاء.

    ``total=False`` يسمح بأن تبدأ الحالة بحقول قليلة وتمتلئ
    تدريجياً عبر العبور في الـ Graph.
    """

    # ---------- Inputs ----------
    raw_essay: str
    metadata: EssayMetadata

    # ---------- Agent 1: Parsing ----------
    normalized_essay: Optional[str]
    linguistic_features: Optional[Dict[str, Any]]

    # ---------- Agent 2: Rubric-Loader ----------
    rubric: Optional[List[Dict[str, Any]]]
    curriculum_context: Optional[str]

    # ---------- Agent 3: Scoring (primary) ----------
    primary_scores: Optional[List[CriterionScore]]
    primary_total: Optional[float]

    # ---------- Agent 4: Critic ----------
    critic_scores: Optional[List[CriterionScore]]
    critic_total: Optional[float]
    disagreement_score: Optional[float]
    needs_human_review: bool

    # ---------- Agent 5: Feedback ----------
    final_feedback: Optional[str]
    next_steps: Optional[List[str]]

    # ---------- Trace & Observability ----------
    agent_trace: List[TraceEvent]


def empty_state(raw_essay: str, metadata: EssayMetadata) -> RafidGraphState:
    """مُنشئ مساعد لبدء حالة نظيفة."""
    return RafidGraphState(
        raw_essay=raw_essay,
        metadata=metadata,
        normalized_essay=None,
        linguistic_features=None,
        rubric=None,
        curriculum_context=None,
        primary_scores=None,
        primary_total=None,
        critic_scores=None,
        critic_total=None,
        disagreement_score=None,
        needs_human_review=False,
        final_feedback=None,
        next_steps=None,
        agent_trace=[],
    )
