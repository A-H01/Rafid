"""LangGraph workflow — wires the five agents into a compiled graph."""
from __future__ import annotations

from datetime import datetime, timezone
from functools import lru_cache

from langgraph.graph import END, StateGraph

from agents.critic_agent import critic_agent
from agents.feedback_agent import feedback_agent
from agents.parsing_agent import parsing_agent
from agents.rubric_agent import rubric_agent
from agents.scoring_agent import scoring_agent
from graph.state import RafidGraphState, TraceEvent


def _human_review_node(state: RafidGraphState) -> dict:
    trace: TraceEvent = {
        "agent": "Human-Review",
        "action": f"Flagged — disagreement {state.get('disagreement_score', 0):.1f} pts exceeds threshold",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": 0,
        "metadata": {"disagreement": state.get("disagreement_score")},
    }
    return {"agent_trace": state.get("agent_trace", []) + [trace]}


def _route_after_critic(state: RafidGraphState) -> str:
    return "human_review" if state.get("needs_human_review") else "feedback"


def _build_graph() -> StateGraph:
    g = StateGraph(RafidGraphState)

    g.add_node("parsing", parsing_agent)
    g.add_node("rubric_loader", rubric_agent)
    g.add_node("scoring", scoring_agent)
    g.add_node("critic", critic_agent)
    g.add_node("human_review", _human_review_node)
    g.add_node("feedback", feedback_agent)

    g.set_entry_point("parsing")
    g.add_edge("parsing", "rubric_loader")
    g.add_edge("rubric_loader", "scoring")
    g.add_edge("scoring", "critic")
    g.add_conditional_edges(
        "critic",
        _route_after_critic,
        {"human_review": "human_review", "feedback": "feedback"},
    )
    g.add_edge("human_review", "feedback")
    g.add_edge("feedback", END)

    return g.compile()


@lru_cache(maxsize=1)
def get_graph():
    return _build_graph()
