from fastapi import FastAPI

from features.business.application.service import BusinessApplicationService
from features.business.domain.service.workflow_service import HierarchicalWorkflowEngine
from features.business.infrastructure.langgraph.engine import (
    LangGraphHierarchicalBusinessEngine,
)
from features.business.presentation.dependencies import (
    provide_business_service,
    provide_workflow_engine,
)
from shared.infra.database import db_manager

business_adapter = LangGraphHierarchicalBusinessEngine(db_manager=db_manager)


def create_workflow_engine() -> HierarchicalWorkflowEngine:
    return business_adapter


def create_business_service() -> BusinessApplicationService:
    return BusinessApplicationService(workflow_engine=business_adapter)


def wire_business_dependencies(app: FastAPI):
    app.dependency_overrides.update(
        {
            provide_workflow_engine: create_workflow_engine,
            provide_business_service: create_business_service,
        }
    )
