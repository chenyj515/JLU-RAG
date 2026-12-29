"""文档管理接口（占位）：上传 / 列表 / 删除政策文件。

后续应串联 ingestion（loader->splitter->indexer）与 storage/vector_store，
第一阶段仅按 docs/API_CONTRACT.md 约定返回 501。
"""

from fastapi import APIRouter, HTTPException

router = APIRouter(tags=["documents"])


@router.post("/api/documents/upload")
def upload_document():
    """POST /api/documents/upload —— 上传政策文件（待实现）。"""
    raise HTTPException(status_code=501, detail="文档上传接口尚未实现（第一阶段骨架）")


@router.get("/api/documents")
def list_documents():
    """GET /api/documents —— 查看已入库文档（待实现）。"""
    raise HTTPException(status_code=501, detail="文档列表接口尚未实现（第一阶段骨架）")


@router.delete("/api/documents/{document_id}")
def delete_document(document_id: str):
    """DELETE /api/documents/{document_id} —— 删除文档及其片段（待实现）。"""
    raise HTTPException(status_code=501, detail="文档删除接口尚未实现（第一阶段骨架）")
