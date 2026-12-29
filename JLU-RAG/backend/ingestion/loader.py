"""文档加载（占位）：后续支持 PDF/Markdown/TXT 等政策文件。

预期产出统一的 DocumentChunk 列表（字段见 backend/schemas.py），
加载时尽量保留标题、页码、章节、发布年份等元数据供检索过滤。
"""
from pathlib import Path


def load_document(path: str | Path):
    """加载单个文件并返回文本/片段（待实现）。"""
    raise NotImplementedError("文档加载尚未实现（第一阶段骨架）")
