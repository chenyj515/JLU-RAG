"""索引构建（占位）：把片段写入 Chroma 并刷新索引版本。

应复用 backend/storage/vector_store.py 的 get_vector_store()，
写入完成后调用 bump_index_version()，保证三人对向量库的访问方式统一。
"""


def index_chunks(chunks, knowledge_base_id: str = "default"):
    """写入片段到向量库（待实现）。"""
    raise NotImplementedError("索引构建尚未实现（第一阶段骨架）")
