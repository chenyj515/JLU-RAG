"""大模型与嵌入模型服务（Ollama）。

模型名与服务地址统一来自 backend/config.py（默认 qwen3:1.7b / bge-m3）。
如果 Ollama 未启动或模型未下载，这里会给出清晰的中文错误提示，
基础工程（健康检查等）不受影响，不会自动下载任何模型。
"""

import httpx

from backend.config import settings


def _check_ollama() -> None:
    """调用前先探活 Ollama，给出可操作的错误提示。"""
    try:
        resp = httpx.get(f"{settings.ollama_base_url}/api/tags", timeout=3.0)
        resp.raise_for_status()
    except Exception as exc:  # 连接拒绝 / 超时等统一提示
        raise RuntimeError(
            f"无法连接本地 Ollama 服务（{settings.ollama_base_url}）。"
            "请先启动 Ollama（运行 `ollama serve`），"
            f"并确认模型已下载：`ollama pull {settings.llm_model}`、"
            f"`ollama pull {settings.embedding_model}`。原始异常见链式报错。"
        ) from exc


def get_llm():
    """返回生成模型实例（ChatOllama）。

    注意：构造对象本身不一定触发网络请求，因此先做一次探活检查。
    """
    from langchain_ollama import ChatOllama

    _check_ollama()
    return ChatOllama(
        model=settings.llm_model,
        base_url=settings.ollama_base_url,
    )


def get_embeddings():
    """返回嵌入模型实例（OllamaEmbeddings，bge-m3）。"""
    from langchain_ollama import OllamaEmbeddings

    _check_ollama()
    return OllamaEmbeddings(
        model=settings.embedding_model,
        base_url=settings.ollama_base_url,
    )
