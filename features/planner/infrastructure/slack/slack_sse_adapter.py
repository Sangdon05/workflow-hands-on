import json

from shared.core.config import settings
from shared.core.logger import get_logger
from shared.infra.remote_mcp import RemoteMCPSessionFactory

from ...domain.service.notification_service import NotificationDomainService

logger = get_logger(__name__)


class SlackSEEMCPNotificationAdapter(NotificationDomainService):
    """공용 원격 FastMCP 서버의 send_slack_approval 도구 호출 어댑터"""

    def __init__(self) -> None:
        self.endpoint_url = settings.REMOTE_MCP_SSE_URL

    async def send_approval_request(
        self,
        thread_id: str,
        city: str,
        max_budget: float,
        plan_summary: str,
    ) -> bool:
        logger.info(
            "[Slack Remote Adapter] 공용 MCP 서버로 알림 전송 위임: tread_id=%s",
            thread_id,
        )
        try:
            async with RemoteMCPSessionFactory.connect_sse(
                self.endpoint_url
            ) as session:
                res = await session.call_tool(
                    name="send_slack_approval",
                    arguments={
                        "task_title": "여행 플래너 승인 대기 알림",
                        "thread_id": thread_id,
                        "metadata_fields": {
                            "여행 도시": city,
                            "가용 예산": f"{max_budget:,.0f}원",
                        },
                    },
                )
                if not res.content:
                    return False

                content = res.content[0]
                if content.type == "text":
                    payload = json.loads(content.text)
                else:
                    return False

                return payload.get("success", False)
        except Exception as exc:  # noqa: BLE001
            logger.error("[Slack Remote Adapter] MCP 도구 호출 실패: %s", exc)
            return False
