"""健康检查接口（第一阶段唯一真实实现的接口）。"""

from fastapi import APIRouter

from backend.config import settings

router = APIRouter(tags=["health"])


@router.get("/api/health")
def health_check():
    """GET /api/health —— 供前端/联调/验收探活使用。"""
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "llm_model": settings.llm_model,
        "embedding_model": settings.embedding_model,
    }
