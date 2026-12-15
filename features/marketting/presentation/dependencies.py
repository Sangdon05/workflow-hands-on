from ..application.service import MarketingApplicationService
from ..domain.service.workflow_service import SupervisorWorkflowEngine


def provide_workflow_engine() -> SupervisorWorkflowEngine:
    raise NotImplementedError


def provide_marketing_service() -> MarketingApplicationService:
    raise NotImplementedError
