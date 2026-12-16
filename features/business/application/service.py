from shared.core.logger import get_logger

from ..domain.service.workflow_service import (
    HierarchicalExecutionResult,
    HierarchicalWorkflowEngine,
)

logger = get_logger(__name__)


class BusinessApplicationService:
    def __init__(self, workflow_engine: HierarchicalWorkflowEngine) -> None:
        self._workflow_engine = workflow_engine

    async def execute_popup_project(
        self,
        project_id: str,
        project_vision: str,
    ) -> HierarchicalExecutionResult:
        logger.info(
            "[Application] 성수 팝업 신사업 프로젝트 시작: proejct_id=%s", project_id
        )

        return await self._workflow_engine.run_popup_project(
            project_id=project_id,
            project_vision=project_vision,
        )
