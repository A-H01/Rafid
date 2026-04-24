"""
الوكيل الناقد (Critic Agent) — نقطة التمايز
=============================================

Input:
    - normalized_essay
    - rubric
    - primary_scores (من Scoring Agent)

Output (يُكتب إلى GraphState):
    - critic_scores: تقييم مستقل.
    - critic_total: المجموع الكلي للناقد.
    - disagreement_score: أكبر فجوة بين أي معيارين.
    - needs_human_review: True إذا تجاوزت الفجوة
      settings.critic_disagreement_threshold.

تصميم مقصود:
    - النموذج مختلف: settings.openai_model_critic (gpt-4o-mini)
      لخلق تنوّع نموذجي (model diversity) يُخفّض التحيز المشترك.
    - الوكيل يُقيّم **قبل** أن يرى التقييم الأولي، ثم يُقارن.
    - إذا رأى تحيزاً (تساهل/قسوة) يذكره صراحة في reasoning.

Human-in-the-Loop:
    عند تجاوز العتبة، يُعلَّم الحالة للعرض في واجهة المعلم
    لمراجعة يدوية — نقطة أمان تعليمي جوهرية.

Prompt:
    CRITIC_AGENT_PROMPT في agents/prompts.py
"""

# TODO(#critic): تنفيذ المراجعة المستقلة + منطق الخلاف.
