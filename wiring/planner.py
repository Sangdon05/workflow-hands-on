from fastapi import FastAPI

from features.planner.application.service import PlannerApplicationService
from features.planner.domain.service.notification_service import (
    NotificationDomainService,
)
from features.planner.domain.service.workflow_service import PlannerWorkflowEngine
from features.planner.infrastructure.langgraph.engine import LangGraphPlannerEngine
from features.planner.infrastructure.slack.slack_sse_adapter import (
    SlackSEEMCPNotificationAdapter,
)
from features.planner.presentation.dependencies import (
    provide_notification_service,
    provide_planner_service,
    provide_workflow_engine,
)
from shared.infra.database import db_manager

workflow_adapter = LangGraphPlannerEngine(db_manager=db_manager)
slack_mcp_adapter = SlackSEEMCPNotificationAdapter()


def create_workflow_engine() -> PlannerWorkflowEngine:
    return workflow_adapter


def create_notification_service() -> NotificationDomainService:
    return slack_mcp_adapter


def create_planner_service() -> PlannerApplicationService:
    return PlannerApplicationService(
        workflow_engine=workflow_adapter,
        notification_service=slack_mcp_adapter,
    )


def wire_planner_dependancise(app: FastAPI) -> None:
    app.dependency_overrides.update(
        {
            provide_workflow_engine: create_workflow_engine,
            provide_notification_service: create_notification_service,
            provide_planner_service: create_planner_service,
        }
    )
