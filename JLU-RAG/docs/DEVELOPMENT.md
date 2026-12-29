# 开发指南

## 环境要求

- Python 3.11（本机已验证 3.11.9）
- [uv](https://docs.astral.sh/uv/)（本机已验证 0.14.0）
- Ollama（可选，基础服务启动不需要；问答/检索功能需要）

## 快速开始

在项目根目录 `JLU-RAG/` 下：

```powershell
# 1) 创建并同步虚拟环境（首次安装全部依赖，需联网）
uv sync

# 2) 启动服务（或直接双击 start.bat）
uv run uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload

# 3) 验证
curl http://127.0.0.1:8000/api/health
# 浏览器交互文档：http://127.0.0.1:8000/docs
```

可选：复制 `.env.example` 为 `.env` 修改模型名/端口（配置项见 `backend/config.py`）。

## Ollama 配置（问答阶段需要）

```powershell
ollama serve                      # 或直接启动 Ollama 应用
ollama pull qwen3:1.7b            # 生成模型
ollama pull bge-m3                # 嵌入模型
curl http://127.0.0.1:11434/api/tags
```

未装 Ollama 时 `/api/health` 仍可正常访问；只有调用 `get_llm()` /
`get_embeddings()` 时才报错，错误信息会提示启动命令与模型名。

## 运行测试

```powershell
uv run pytest
```

## 目录与职责速查

- 改配置：`backend/config.py`（路径由文件位置推导，禁止写个人绝对路径）
- 改数据结构：`backend/schemas.py`（改字段必须同步 `docs/API_CONTRACT.md`）
- 改接口：`backend/api/*.py`；检索统一入口：`backend/retrieval/retrieval_service.py`
- 向量库访问：`backend/storage/vector_store.py`；SQLite：`backend/storage/database.py`
- 运行时数据目录（`data/chroma`、`data/sqlite`、`data/uploads`）不存在时自动创建

## 三人并行开发建议（第二阶段）

1. **入库模块**：`backend/ingestion/`（loader/splitter/indexer）+
   `api/documents.py` + `storage/vector_store.py` 写入侧
2. **检索模块**：`backend/retrieval/` 全部文件（改写→双路检索→RRF→重排），
   落地 `retrieval_service.retrieve()`
3. **问答模块**：`backend/services/`（llm/prompt/chat）+ `api/chat.py`
   （含 SSE 流式）+ `api/history.py` 与 `storage/database.py` 的会话表

衔接顺序建议：入库先行产出可检索语料 → 检索模块用 `/api/retrieval/debug`
单独验收 → 问答模块最后串联生成与历史记录。
