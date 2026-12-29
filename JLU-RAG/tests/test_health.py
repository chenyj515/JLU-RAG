"""基础验收测试：健康检查与公共数据模型可正常导入/构造。"""

from fastapi.testclient import TestClient

from backend.main import app
from backend.schemas import (
    ChatMessage,
    DocumentChunk,
    RetrievalDebug,
    RetrievalResult,
    RetrievedDocument,
)

client = TestClient(app)


def test_health():
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["llm_model"] == "qwen3:1.7b"
    assert data["embedding_model"] == "bge-m3"


def test_schemas_defaults():
    chunk = DocumentChunk(
        chunk_id="c1", document_id="d1", content="正文",
        source="教务处", title="学籍管理规定",
    )
    assert chunk.knowledge_base_id == "default"
    assert chunk.page is None

    doc = RetrievedDocument(**chunk.model_dump())
    assert doc.rrf_score is None and doc.final_rank is None

    msg = ChatMessage(role="user", content="如何申请奖学金？")
    assert msg.role == "user"

    result = RetrievalResult(original_query="转专业条件？")
    assert result.documents == [] and result.insufficient_evidence is False
    assert RetrievalDebug().dense_weight == 1.0
