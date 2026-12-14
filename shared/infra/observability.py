from langfuse.langchain import CallbackHandler


class ObservabilityManager:
    @staticmethod
    def get_langfuse_handler() -> CallbackHandler:
        """
        최신 Langfuse SDK 기준 콜백 핸들러 반환
        LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_BASE_URL
        """
        return CallbackHandler()
