"""FastAPI 应用入口。

启动方式（项目根目录执行）：
    uv run uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
或直接运行 start.bat。健康检查：GET /api/health
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

from backend.api import chat, documents, health, history
from backend.config import settings
from backend.retrieval import retrieval_service
from backend.schemas import RetrievalDebugRequest
from backend.storage.database import init_db

# 1) 确保运行时目录存在（data/chroma、data/sqlite、data/uploads 等）
settings.ensure_dirs()

@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """启动时初始化 SQLite（表不存在时自动创建）。"""
    init_db()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="吉小智——高校政策智能问答及办事辅助系统（第一阶段：工程骨架）",
    lifespan=lifespan,
)

# 2) 注册已拆分到 backend/api/ 的路由
app.include_router(health.router)
app.include_router(chat.router)
app.include_router(documents.router)
app.include_router(history.router)

# 3) 检索调试接口：属于检索模块，先在入口集中注册（后续可拆到 api/retrieval.py）
debug_router = APIRouter(tags=["retrieval"])


@debug_router.post("/api/retrieval/debug")
def retrieval_debug(req: RetrievalDebugRequest):
    """POST /api/retrieval/debug —— 查看检索过程（待检索模块实现后接通）。"""
    return retrieval_service.retrieve(
        query=req.query,
        history=req.history or None,
        knowledge_base_id=req.knowledge_base_id,
        top_k=req.top_k,
        filters=req.filters or None,
    )


app.include_router(debug_router)
