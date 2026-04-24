"""
وكيل المعايير (Rubric-Loader Agent)
========================================

Input:
    - metadata.grade_level / metadata.task_type / metadata.subject
    - normalized_essay (كسياق إضافي لتحسين الاسترجاع)

Output (يُكتب إلى GraphState):
    - rubric: قائمة معايير تقييم مُستخرجة من المنهج
      [{ name, weight, levels: [excellent, good, needs_improvement] }, ...]
    - curriculum_context: النص المسترجع من المنهج (للاستشهاد)

الآلية:
    1) بناء استعلام من metadata + مقتطف من المقال.
    2) استرجاع أعلى-k مقاطع من Qdrant (collection = rafid_curriculum).
    3) تمرير السياق المسترجع إلى LLM ليستخرج المعايير بصيغة JSON.

Prompt (راجعه لاحقاً):
    RUBRIC_AGENT_PROMPT في agents/prompts.py
"""

# TODO(#rubric): تنفيذ الاسترجاع + استخراج المعايير.
