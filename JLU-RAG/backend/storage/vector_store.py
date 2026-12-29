"""Chroma 向量数据库访问。

第一阶段目标：向量库可以正常初始化并读取空知识库。
具体的写入（ingestion/indexer）与检索由对应模块负责人实现，
这里只提供统一的获取入口，避免三人各自 new 一个客户端。
"""

from backend.config import settings
from backend.schemas import DocumentChunk
from backend.services.llm_service import get_embeddings


def _collection_name(knowledge_base_id: str) -> str:
    """知识库 ID -> Chroma collection 名（统一规则，不要私自改名）。"""
    safe = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in knowledge_base_id)
    return f"kb_{safe}" if safe else "kb_default"


def get_vector_store(knowledge_base_id: str = "default"):
    """获取指定知识库的 Chroma 向量库实例。

    如果 Ollama / 嵌入模型不可用，Chroma 初始化本身仍可成功，
    但后续写入/向量检索会失败，届时请检查 Ollama 是否启动、
    bge-m3 模型是否已 `ollama pull bge-m3`。
    """
    # 延迟导入：避免仅启动健康检查时也加载重型依赖
    from langchain_chroma import Chroma

    settings.chroma_dir.mkdir(parents=True, exist_ok=True)
    return Chroma(
        collection_name=_collection_name(knowledge_base_id),
        embedding_function=get_embeddings(),
        persist_directory=str(settings.chroma_dir),
    )


def get_all_chunks(knowledge_base_id: str = "default") -> list[DocumentChunk]:
    """读取知识库已入库的全部片段；空库时返回空列表。"""
    store = get_vector_store(knowledge_base_id)
    try:
        result = store.get()
    except Exception:
        # 空知识库的新 collection 可能是空的，统一返回空列表保证初版可启动
        return []

    ids = result.get("ids") or []
    documents = result.get("documents") or []
    metadatas = result.get("metadatas") or []

    chunks: list[DocumentChunk] = []
    for i, chunk_id in enumerate(ids):
        meta = metadatas[i] if i < len(metadatas) and metadatas[i] else {}
        chunks.append(
            DocumentChunk(
                chunk_id=chunk_id,
                document_id=str(meta.get("document_id", "")),
                content=documents[i] if i < len(documents) else "",
                source=str(meta.get("source", "")),
                source_url=meta.get("source_url"),
                title=str(meta.get("title", "")),
                page=meta.get("page"),
                section=meta.get("section"),
                year=meta.get("year"),
                college=meta.get("college"),
                category=meta.get("category"),
                knowledge_base_id=knowledge_base_id,
            )
        )
    return chunks


# 索引版本：保存在一个简单的 meta 文件里，indexer 每次重建索引时自增。
# 第一阶段提供基础读写实现，版本策略后续可迁移到 SQLite。
def _index_version_path(knowledge_base_id: str):
    settings.chroma_dir.mkdir(parents=True, exist_ok=True)
    safe = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in knowledge_base_id)
    return settings.chroma_dir / f".version_{safe or 'default'}.txt"


def get_index_version(knowledge_base_id: str = "default") -> str:
    """获取知识库索引版本；从未建过索引时返回 "0"。"""
    path = _index_version_path(knowledge_base_id)
    if not path.exists():
        return "0"
    return path.read_text(encoding="utf-8").strip() or "0"


def bump_index_version(knowledge_base_id: str = "default") -> str:
    """索引重建后调用：版本号自增并返回新版本（供 indexer 使用）。"""
    current = get_index_version(knowledge_base_id)
    try:
        nxt = str(int(current) + 1)
    except ValueError:
        nxt = "1"
    _index_version_path(knowledge_base_id).write_text(nxt, encoding="utf-8")
    return nxt
