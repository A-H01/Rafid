"""
وكيل التقييم (Scoring Agent)
========================================

Input:
    - normalized_essay
    - rubric (من Rubric-Loader Agent)

Output (يُكتب إلى GraphState):
    - primary_scores: قائمة CriterionScore لكل معيار.
    - primary_total: المجموع الكلي.

قواعد صارمة:
    1) كل درجة يجب أن تُرفق باقتباس مباشر من نص الطالب.
    2) بدون اقتباس ⇒ لا درجة (فرض ذلك في structured output).
    3) ملاحظة بنّاءة قصيرة لكل معيار.

النموذج:
    settings.openai_model_primary  (افتراضياً gpt-4o)

Prompt:
    SCORING_AGENT_PROMPT في agents/prompts.py
"""

# TODO(#scoring): تنفيذ التقييم مع structured output + اقتباسات.
