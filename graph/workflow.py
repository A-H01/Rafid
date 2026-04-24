"""
بناء الـ LangGraph — يُكتب لاحقاً.

هيكل متوقَّع:
--------------
    from langgraph.graph import StateGraph, END
    from .state import RafidGraphState

    def build_graph():
        g = StateGraph(RafidGraphState)
        g.add_node("parse",   parsing_agent.run)
        g.add_node("rubric",  rubric_agent.run)
        g.add_node("score",   scoring_agent.run)
        g.add_node("critic",  critic_agent.run)
        g.add_node("feedback", feedback_agent.run)

        g.set_entry_point("parse")
        g.add_edge("parse",  "rubric")
        g.add_edge("rubric", "score")
        g.add_edge("score",  "critic")

        # تفرّع شرطي: إذا احتاج مراجعة بشرية → نهاية
        g.add_conditional_edges(
            "critic",
            lambda s: "human" if s["needs_human_review"] else "feedback",
            {"human": END, "feedback": "feedback"},
        )
        g.add_edge("feedback", END)
        return g.compile()
"""
