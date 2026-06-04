from langgraph.graph import (
    StateGraph,
    START,
    END
)

from app.schemas.state import AgentState

from app.agents.planner_agent import PlannerAgent
from app.agents.extractor_agent import ExtractorAgent
from app.agents.medication_agent import MedicationAgent
from app.agents.conflict_agent import ConflictAgent
from app.agents.safety_agent import SafetyAgent
from app.agents.summary_agent import SummaryAgent

planner = PlannerAgent()
extractor = ExtractorAgent()
medication = MedicationAgent()
conflict = ConflictAgent()
safety = SafetyAgent()
summary = SummaryAgent()

MAX_ITERATIONS = 10


def planner_node(state):
    state["iteration_count"] += 1
    return state


def extractor_node(state):
    return extractor.run(state)


def medication_node(state):
    return medication.run(state)


def conflict_node(state):
    return conflict.run(state)


def safety_node(state):
    return safety.run(state)


def summary_node(state):
    return summary.run(state)


def router(state):

    if state["iteration_count"] >= MAX_ITERATIONS:
        return "summary"

    return planner.run(state)


graph = StateGraph(AgentState)

graph.add_node("planner", planner_node)
graph.add_node("extract", extractor_node)
graph.add_node("medication", medication_node)
graph.add_node("conflict", conflict_node)
graph.add_node("safety", safety_node)
graph.add_node("summary", summary_node)

graph.add_edge(START, "planner")

graph.add_conditional_edges(
    "planner",
    router,
    {
        "extract": "extract",
        "medication": "medication",
        "conflict": "conflict",
        "safety": "safety",
        "summary": "summary"
    }
)

graph.add_edge("extract", "planner")
graph.add_edge("medication", "planner")
graph.add_edge("conflict", "planner")
graph.add_edge("safety", "planner")

graph.add_edge("summary", END)

workflow = graph.compile()