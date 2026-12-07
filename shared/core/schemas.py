from datetime import UTC, datetime
from typing import Any, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")
type ErrorType = dict[str, list[str]] | list[str] | Any


class APIResponse[T](BaseModel):
    success: bool = Field(description="처리 성공 여부")
    code: str | None = Field(
        None, description="비즈니스 식별 코드 (성공 시 OK, 실패 시 에러 코드)"
    )
    message: str | None = Field(None, description="설명 메시지")
    errors: ErrorType | None = Field(None, description="세부 오류 내용")
    data: T | None = Field(None, description="응답 데이터")
    responded_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC), description="응답 시각(UTC)"
    )

    @classmethod
    def ok(
        cls,
        data: T | None = None,
        message: str = "요청이 성공적으로 처리되었습니다.",
        code: str = "OK",
    ) -> "APIResponse[T]":
        return cls(success=True, code=code, message=message, errors=None, data=data)

    @classmethod
    def fail(
        cls,
        message: str,
        code: str = "BAD_REQUEST",
        errors: ErrorType | None = None,
    ) -> "APIResponse[T]":
        return cls(success=False, code=code, message=message, errors=errors, data=None)
