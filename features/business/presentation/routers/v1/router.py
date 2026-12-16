from typing import Annotated

from fastapi import APIRouter, Depends, status

from shared.core.schemas import APIResponse

from ....application.service import BusinessApplicationService
from ....presentation.dependencies import provide_business_service
from ....presentation.schemas import BusinessProejctRequest, BusinessProjectResponse

router = APIRouter(
    prefix="/v1/business", tags=["Seongsu Popup Headquarter (Hierarchical)"]
)


@router.post(
    "/projects",
    response_model=APIResponse[BusinessProjectResponse],
    status_code=status.HTTP_201_CREATED,
)
async def run_popup_project(
    req: BusinessProejctRequest,
    service: Annotated[BusinessApplicationService, Depends(provide_business_service)],
):
    result = await service.execute_popup_project(
        req.project_id,
        req.project_vision,
    )

    return APIResponse.ok(
        data=BusinessProjectResponse(
            project_id=result.project_id,
            status=result.status.value,
            final_output=result.final_output,
        )
    )
