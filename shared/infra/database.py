from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg import AsyncConnection
from psycopg.rows import DictRow, dict_row
from psycopg_pool import AsyncConnectionPool

from ..core.config import settings
from ..core.logger import get_logger

logger = get_logger(__name__)


class DatabaseManager:
    """애플리케이션 전역 PostgreSQL 연결 풀 및 LangGraph 체크포인터 팩토리"""

    def __init__(self) -> None:
        self.db_url = settings.DATABASE_URL.replace(
            "postgresql+psycopg://", "postgresql://"
        )
        self.pool: AsyncConnectionPool[AsyncConnection[DictRow]] | None = None

    async def initialize(self) -> None:
        logger.info("[DB] 전역 PostgreSQL 풀 초기화 시작")
        self.pool = AsyncConnectionPool(
            conninfo=self.db_url,
            max_size=20,
            kwargs={"autocommit": True, "row_factory": dict_row},
        )
        await self.pool.open()

        async with self.pool.connection() as conn:
            saver = AsyncPostgresSaver(conn)
            await saver.setup()
        logger.info("[DB] PostgreSQL 풀 및 체크포인터 초기화 완료")

    def get_pool(self) -> AsyncConnectionPool[AsyncConnection[DictRow]]:
        if self.pool is None:
            raise RuntimeError("DatabaseManager.initialize()가 먼저 호출되어야 합니다")
        return self.pool

    async def close(self) -> None:
        if self.pool:
            await self.pool.close()
            logger.info("[DB] PostgreSQL 풀 종료 완료")

    def get_checkpointer(self, conn: AsyncConnection[DictRow]) -> AsyncPostgresSaver:
        return AsyncPostgresSaver(conn)


db_manager = DatabaseManager()
