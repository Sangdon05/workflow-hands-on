from typing import Annotated, TypedDict


def merge_campaign_records(
    current: list[str],
    update: list[str] | str,
) -> list[str]:
    if isinstance(update, str):
        return current + [update]

    return current + update if update else current


class MarketingTeamState(TypedDict):
    """바이럴 마케팅팀 공유 상태 스키마"""

    concept_theme: str
    history: Annotated[list[str], merge_campaign_records]
    next_worker: str
    final_output: str
    iteration_count: int
