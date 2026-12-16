from langgraph.graph import END, START, StateGraph

from shared.core.logger import get_logger

from ...domain.state import FnbProductTeamState, PopupHeadquarterState
from ...infrastructure.langgraph.headquarter_supervisor import (
    headquarter_supervisor_node,
)
from ...infrastructure.langgraph.subgraphs.fnb_team import fnb_team_app

logger = get_logger(__name__)


async def call_fnb_team_subgraph(state: PopupHeadquarterState) -> dict:
    """
    [상태 격리 및 변환 래퍼 노드]
    상위 본부 상태(PopupHeadquarterState) -> 하위 팀 상태(FnbProductTea출State) 변환 호출
    """
    logger.info("[Hierarchy] 총괄 본부장 -> F&B 상품기획팀 서브그래프로 작업 위임")
    sub_input = FnbProductTeamState(
        menu_task=state["project_vision"],
        recipe_and_costing="",
    )
    sub_output = await fnb_team_app.ainvoke(sub_input)

    return {"final_launch_spec": sub_output.get("recipe_and_costing", "")}


def route_division(state: PopupHeadquarterState) -> str:
    return state.get("assigned_division", "FINISH")


def build_hierarchical_popup_graph() -> StateGraph:
    top_builder = StateGraph(PopupHeadquarterState)

    HEADQUARTER_SUPERVISOR_NODE = "headquarter_supervisor"
    FNB_TEAM_NODE = "fnb_team_node"

    top_builder.add_node(HEADQUARTER_SUPERVISOR_NODE, headquarter_supervisor_node)
    top_builder.add_node(FNB_TEAM_NODE, call_fnb_team_subgraph)

    top_builder.add_edge(START, HEADQUARTER_SUPERVISOR_NODE)
    top_builder.add_edge(FNB_TEAM_NODE, HEADQUARTER_SUPERVISOR_NODE)

    top_builder.add_conditional_edges(
        HEADQUARTER_SUPERVISOR_NODE,
        route_division,
        {
            "fnb_product_team": FNB_TEAM_NODE,
            "FINISH": END,
        },
    )
    return top_builder
