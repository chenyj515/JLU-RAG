"""文本切分（占位）：把长文档切成 DocumentChunk。

后续策略（章节感知切分、chunk_size/overlap 等）由入库模块负责人选定，
切分时必须把元数据（source/title/page/section/year/college/category）带到每个片段。
"""


def split_text(text: str, **kwargs):
    """切分文本（待实现）。"""
    raise NotImplementedError("文本切分尚未实现（第一阶段骨架）")
