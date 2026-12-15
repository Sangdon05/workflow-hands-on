from langgraph.graph import END, START, StateGraph

from ...domain.state import MarketingTeamState
from ..langgraph.supervisor import marketing_supervisor_node
from ..langgraph.workers import copywriter_node, trend_researcher_node


def route_marketing_step(state: MarketingTeamState) -> str:
    if state.get("iteration_count", 0) >= 5:
        return "FINISH"
    return state.get("next_worker", "FINISH")


def build_marketing_supervisor_graph() -> StateGraph:
    builder = StateGraph(MarketingTeamState)

    MARKETING_SUPERVISOR_NODE = "marketing_supervisor"
    TREND_RESEARCHER_NODE = "trend_researcher"
    COPYWRITER_NODE = "copywriter"

    builder.add_node(MARKETING_SUPERVISOR_NODE, marketing_supervisor_node)
    builder.add_node(TREND_RESEARCHER_NODE, trend_researcher_node)
    builder.add_node(COPYWRITER_NODE, copywriter_node)

    builder.add_edge(START, MARKETING_SUPERVISOR_NODE)
    builder.add_edge(TREND_RESEARCHER_NODE, MARKETING_SUPERVISOR_NODE)

    builder.add_conditional_edges(
        MARKETING_SUPERVISOR_NODE,
        route_marketing_step,
        {
            "trend_researcher": TREND_RESEARCHER_NODE,
            "copywriter": COPYWRITER_NODE,
            "FINISH": END,
        },
    )

    return builder
