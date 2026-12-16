from langgraph.graph.state import RunnableConfig

from shared.infra.database import DatabaseManager
from shared.infra.observability import ObservabilityManager

from ...domain.enums import ProjectStatus
from ...domain.service.workflow_service import (
    HierarchicalExecutionResult,
    HierarchicalWorkflowEngine,
)
from ...infrastructure.langgraph.workflow import build_hierarchical_popup_graph


class LangGraphHierarchicalBusinessEngine(HierarchicalWorkflowEngine):
    def __init__(self, db_manager: DatabaseManager) -> None:
        self._db_manager = db_manager
        self._base_engine = build_hierarchical_popup_graph()

    async def run_popup_project(
        self, project_id: str, project_vision: str
    ) -> HierarchicalExecutionResult:
        handler = ObservabilityManager.get_langfuse_handler()

        async with self._db_manager.get_pool().connection() as conn:
            checkpointer = self._db_manager.get_checkpointer(conn)
            app = self._base_engine.compile(checkpointer=checkpointer)

            config = RunnableConfig(
                configurable={"thread_id": project_id},
                callbacks=[handler],
                metadata={
                    "langfuse_session_id": project_id,
                    "langfuse_tags": ["seongsu_popup", "hierarchical_team", "subgraph"],
                },
            )
            initial_state = {
                "project_vision": project_vision,
                "assigned_division": "",
                "final_launch_spec": "",
            }

            output = await app.ainvoke(initial_state, config=config)

            return HierarchicalExecutionResult(
                project_id=project_id,
                status=ProjectStatus.LAUNCH_READY,
                final_output=output.get("final_launch_spec", ""),
            )
