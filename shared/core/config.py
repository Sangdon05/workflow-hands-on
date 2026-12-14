import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "openai")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-6-luna")
    REASONING_EFFORT: str = os.getenv("REASONING_EFFORT", "low")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

    DATABASE_URL: str = os.getenv(
        "database_url", "postgresql+psycopg://postgres:postgres@localhost:5432/postgres"
    )

    REMOTE_MCP_SSE_URL: str = os.getenv(
        "REMOTE_MCP_SSE_URL", "http://localhost:8001/sse"
    )

    LANGFUSE_PUBLIC_KEY: str = os.getenv("LANGFUSE_PUBLIC_KEY", "")
    LANGFUSE_SECRET_KEY: str = os.getenv("LANGFUSE_SECRET_KEY", "")
    LANGFUSE_BASE_URL: str = os.getenv("LANGFUSE_BASE_URL", "")


settings = Settings()
