from fastapi import FastAPI

from features.marketting.application.service import MarketingApplicationService
from features.marketting.domain.service.workflow_service import SupervisorWorkflowEngine
from features.marketting.infrastructure.langgraph.engine import (
    LangGraphMarketingSupervisorEngine,
)
from features.marketting.presentation.dependencies import (
    provide_marketing_service,
    provide_workflow_engine,
)
from shared.infra.database import db_manager

marketing_adapter = LangGraphMarketingSupervisorEngine(db_manager=db_manager)


def create_workflow_engine() -> SupervisorWorkflowEngine:
    return marketing_adapter


def create_marketing_service() -> MarketingApplicationService:
    return MarketingApplicationService(workflow_engine=marketing_adapter)


def wire_marketing_dependencies(app: FastAPI):
    app.dependency_overrides.update(
        {
            provide_workflow_engine: create_workflow_engine,
            provide_marketing_service: create_marketing_service,
        }
    )
