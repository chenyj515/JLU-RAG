"""检索服务统一入口。

问答服务和 /api/retrieval/debug 都必须经过这里的 retrieve()，
保证接口签名稳定，内部算法（改写/过滤/双路检索/融合/重排）可替换。
"""

from backend.schemas import ChatMessage, RetrievalResult


def retrieve(
    query: str,
    history: list[ChatMessage] | None = None,
    knowledge_base_id: str = "default",
    top_k: int = 5,
    filters: dict | None = None,
) -> RetrievalResult:
    """
    执行知识库检索。
    后续由检索模块负责人实现。
    """
    raise NotImplementedError("检索服务尚未实现（第一阶段仅定义接口）")
