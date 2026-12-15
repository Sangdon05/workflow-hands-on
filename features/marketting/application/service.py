from shared.core.logger import get_logger

from ..domain.service.workflow_service import (
    SupervisorExecutionResult,
    SupervisorWorkflowEngine,
)

logger = get_logger(__name__)


class MarketingApplicationService:
    def __init__(self, workflow_engine: SupervisorWorkflowEngine) -> None:
        self._workflow_engine = workflow_engine

    async def run_popup_campaign(
        self, thread_id: str, concept_theme: str
    ) -> SupervisorExecutionResult:
        logger.info(
            "[Application] 성수동 팝업 마케팅 기획 요청: thread_id=%s, theme=%s",
            thread_id,
            concept_theme,
        )
        return await self._workflow_engine.execute_campaign(
            thread_id=thread_id,
            concept_theme=concept_theme,
        )
