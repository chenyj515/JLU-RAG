"""元数据过滤（占位）：按 year/college/category 等过滤候选片段。"""


def apply_filters(chunks, filters: dict | None = None):
    """按过滤条件筛选片段。无条件时原样返回（可先实现此简单逻辑）。"""
    if not filters:
        return list(chunks)
    raise NotImplementedError("元数据过滤尚未实现（第一阶段骨架）")
