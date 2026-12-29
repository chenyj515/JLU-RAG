"""项目统一配置。

所有模型名称、服务地址、数据库/向量库路径都从这里读取，
三位成员不要在业务代码里硬编码绝对路径或模型名。
路径均由本文件位置推导，换电脑/换目录可直接运行。
"""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# 项目根目录：backend 的上一级（基于文件位置推导，不写个人绝对路径）
PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"
DATA_DIR = PROJECT_ROOT / "data"
KNOWLEDGE_BASE_DIR = DATA_DIR / "knowledge_base"
UPLOADS_DIR = DATA_DIR / "uploads"
CHROMA_DIR = DATA_DIR / "chroma"
SQLITE_DIR = DATA_DIR / "sqlite"
SQLITE_PATH = SQLITE_DIR / "jlu_rag.db"


class Settings(BaseSettings):
    """应用配置，可用环境变量或项目根目录的 .env 覆盖。"""

    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # 服务
    app_name: str = "JLU-RAG"
    app_version: str = "0.1.0"
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    # Ollama（本地大模型服务）
    ollama_base_url: str = "http://127.0.0.1:11434"
    llm_model: str = "qwen3:1.7b"
    embedding_model: str = "bge-m3"

    # 路径（默认即项目内 data/ 下的目录，一般无需改成绝对路径）
    knowledge_base_dir: Path = KNOWLEDGE_BASE_DIR
    uploads_dir: Path = UPLOADS_DIR
    chroma_dir: Path = CHROMA_DIR
    sqlite_path: Path = SQLITE_PATH

    # 默认知识库与检索
    default_knowledge_base_id: str = "default"
    default_top_k: int = 5

    def ensure_dirs(self) -> None:
        """启动时确保运行时目录存在，不存在则自动创建。"""
        for path in (
            self.knowledge_base_dir,
            self.uploads_dir,
            self.chroma_dir,
            self.sqlite_path.parent,
        ):
            path.mkdir(parents=True, exist_ok=True)


# 全局单例，业务代码统一 `from backend.config import settings`
settings = Settings()
