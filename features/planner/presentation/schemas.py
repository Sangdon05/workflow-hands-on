from pydantic import BaseModel, Field

from ..domain.enums import ApprovalAction


class CreatePlanRequest(BaseModel):
    thread_id: str = Field(min_length=2, description="세션 고유 식별자")
    city: str = Field(min_length=2, description="여행 목적지 도시")
    max_budget: float = Field(250000.0, gt=0, description="최대 가용 예산")
    prompt: str = Field(description="일정 요청 프롬프트")


class ManualApprovalRequest(BaseModel):
    action: ApprovalAction = Field(description="심사 결정 (APPROVE, REJECT, MODIFY)")
    comment: str | None = Field(None, description="피드백 코멘트")
    override_budget: float | None = Field(None, description="수정 예산")


class RollbackRequest(BaseModel):
    steps_back: int = Field(1, ge=1, description="되돌릴 체크포인트 단계 수")
    override_instruction: str = Field(description="롤백 지점에 주입할 새로운 지시사항")


class PlanWorkflowResponse(BaseModel):
    thread_id: str
    status: str
    current_plan: str
    is_interrupted: bool = False
