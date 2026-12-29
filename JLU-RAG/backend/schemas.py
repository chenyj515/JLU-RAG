"""公共数据结构（Pydantic 模型）。

三位成员共同遵守：检索、入库、问答、接口层之间传递的数据都以这里的
模型为准。字段含义见 docs/API_CONTRACT.md 与 docs/PROJECT_SPEC.md。
"""

from typing import Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """一条对话消息。"""

    # 只允许 user / assistant 两种角色（system 等内部角色不要放进公开结构）
    role: Literal["user", "assistant"]
    content: str


class DocumentChunk(BaseModel):
    """政策文档的一个文本片段（入库与检索的最小单位）。"""

    chunk_id: str
    document_id: str
    content: str
    # 来源信息：标题与原文出处，前端展示「政策来源」时使用
    source: str
    source_url: str | None = None
    title: str
    page: int | None = None
    section: str | None = None
    # 元数据：供检索模块做过滤（年份 / 学院 / 类别）
    year: int | None = None
    college: str | None = None
    category: str | None = None
    knowledge_base_id: str = "default"


class RetrievedDocument(DocumentChunk):
    """排序后的检索结果：在片段基础上增加混合检索各阶段分数与名次。

    第一阶段只定义结构，字段均可为空，具体计算由检索模块负责人实现。
    """

    dense_rank: int | None = None
    bm25_rank: int | None = None
    dense_score: float | None = None
    bm25_score: float | None = None
    rrf_score: float | None = None
    rerank_score: float | None = None
    final_rank: int | None = None


class RetrievalDebug(BaseModel):
    """检索过程调试信息，用于 /api/retrieval/debug 与前端可视化。"""

    expanded_queries: list[str] = Field(default_factory=list)
    filters: dict = Field(default_factory=dict)
    dense_count: int = 0
    bm25_count: int = 0
    fusion_count: int = 0
    final_count: int = 0
    dense_weight: float = 1.0
    bm25_weight: float = 1.0
    total_time_ms: float = 0.0
    stage_timings: dict[str, float] = Field(default_factory=dict)
    ranking_details: list[dict] = Field(default_factory=list)


class RetrievalResult(BaseModel):
    """一次检索的统一返回结构（检索服务的返回值）。"""

    original_query: str
    rewritten_query: str = ""
    documents: list[RetrievedDocument] = Field(default_factory=list)
    debug: RetrievalDebug = Field(default_factory=RetrievalDebug)
    # 证据不足标记：后续生成模块可据此提示「未找到可靠依据」
    insufficient_evidence: bool = False


# ---------------------------------------------------------------------------
# API 请求/响应结构（与 docs/API_CONTRACT.md 保持一致）
# ---------------------------------------------------------------------------


class ChatRequest(BaseModel):
    """POST /api/chat 请求体。"""

    message: str
    session_id: str | None = None
    knowledge_base_id: str = "default"
    top_k: int = 5
    filters: dict = Field(default_factory=dict)


class ChatResponse(BaseModel):
    """POST /api/chat 响应体（第一阶段仅约定结构，接口返回 501）。"""

    session_id: str
    answer: str
    sources: list[RetrievedDocument] = Field(default_factory=list)
    insufficient_evidence: bool = False


class RetrievalDebugRequest(BaseModel):
    """POST /api/retrieval/debug 请求体。"""

    query: str
    history: list[ChatMessage] = Field(default_factory=list)
    knowledge_base_id: str = "default"
    top_k: int = 5
    filters: dict = Field(default_factory=dict)
