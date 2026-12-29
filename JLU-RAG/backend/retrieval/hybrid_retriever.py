"""混合检索编排（占位）：组合 dense + bm25，交给 rrf 融合、reranker 重排。"""


def hybrid_search(query: str, knowledge_base_id: str = "default", top_k: int = 5):
    """混合检索（待实现）。"""
    raise NotImplementedError("混合检索尚未实现（第一阶段骨架）")
