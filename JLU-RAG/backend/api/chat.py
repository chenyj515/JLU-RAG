"""问答接口（占位）：普通问答与 SSE 流式问答。

第一阶段仅按 docs/API_CONTRACT.md 约定返回 501，接口签名与事件类型
都先定死，后续由问答模块负责人替换为真实实现（调用
backend/services/chat_service.py 与 retrieval/retrieval_service.py）。
"""

from fastapi import APIRouter, HTTPException

from backend.schemas import ChatRequest

router = APIRouter(tags=["chat"])


@router.post("/api/chat")
def chat(req: ChatRequest):
    """POST /api/chat —— 普通问答（待实现）。"""
    raise HTTPException(status_code=501, detail="问答接口尚未实现（第一阶段骨架），见 docs/API_CONTRACT.md")


@router.post("/api/chat/stream")
def chat_stream(req: ChatRequest):
    """POST /api/chat/stream —— 流式问答 SSE（待实现）。

    约定事件类型：meta / token / sources / debug / done / error，
    事件格式为 SSE 的 `event: <类型>` + `data: <JSON>` 两行。
    """
    raise HTTPException(status_code=501, detail="流式问答接口尚未实现（第一阶段骨架），见 docs/API_CONTRACT.md")
