"""历史会话接口（占位）：列表 / 详情 / 删除。

后续应通过 backend/storage/database.py 的 SQLite 连接实现，
第一阶段仅按 docs/API_CONTRACT.md 约定返回 501。
"""

from fastapi import APIRouter, HTTPException

router = APIRouter(tags=["history"])


@router.get("/api/sessions")
def list_sessions():
    """GET /api/sessions —— 查看历史会话列表（待实现）。"""
    raise HTTPException(status_code=501, detail="历史会话接口尚未实现（第一阶段骨架）")


@router.get("/api/sessions/{session_id}")
def get_session(session_id: str):
    """GET /api/sessions/{session_id} —— 查看会话详情（待实现）。"""
    raise HTTPException(status_code=501, detail="历史会话接口尚未实现（第一阶段骨架）")


@router.delete("/api/sessions/{session_id}")
def delete_session(session_id: str):
    """DELETE /api/sessions/{session_id} —— 删除会话（待实现）。"""
    raise HTTPException(status_code=501, detail="历史会话接口尚未实现（第一阶段骨架）")
