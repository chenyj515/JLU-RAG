"""问答服务（占位）。

后续由问答模块负责人实现完整流程：
用户提问 -> retrieval.retrieve() -> llm_service.get_llm() 生成回答
-> 保存会话历史（storage/database.py）-> 返回答案与政策来源。
第一阶段不实现完整 RAG，只预留统一入口。
"""

from backend.schemas import ChatMessage, ChatResponse


def chat(message: str, history: list[ChatMessage] | None = None,
         knowledge_base_id: str = "default", top_k: int = 5,
         filters: dict | None = None) -> ChatResponse:
    """普通问答入口（待实现）。"""
    raise NotImplementedError("问答服务尚未实现（第一阶段骨架），见 docs/DEVELOPMENT.md")
