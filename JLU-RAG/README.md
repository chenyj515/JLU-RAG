# 吉小智 · JLU-RAG

**吉小智——基于混合检索与用户画像的高校政策智能问答及办事辅助系统**

面向吉林大学学生，回答奖学金与学生资助、推免保研、转专业、学籍管理、
考试管理、毕业要求等校园政策问题。基于 RAG：检索学校政策文件原文，
为学生提供有依据、可溯源的问答。

流程：用户提问 → 问题处理 → 文档检索 → 相关内容排序 → 大模型生成回答 →
展示答案及政策来源。后续将增加多轮对话、政策版本对比、用户画像、
检索过程可视化等功能。

> **当前状态：第一阶段初版工程骨架。** 已实现公共配置、数据结构、
> 健康检查接口与基础服务入口；完整 RAG 检索与问答生成尚未实现（接口占位）。
> 接口契约见 [`docs/API_CONTRACT.md`](docs/API_CONTRACT.md)。

## 技术栈

Python 3.11 · uv · FastAPI · LangChain · Ollama（qwen3:1.7b / bge-m3）·
ChromaDB · BM25 + jieba · SQLite · Pydantic · pytest
（前端 Vue3 + Element Plus 后续开发）

## 快速开始

环境：Python 3.11 + [uv](https://docs.astral.sh/uv/)。

```powershell
uv sync          # 创建 .venv 并安装依赖（首次需联网）
uv run uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

或直接运行项目根目录的 `start.bat`。

启动后访问：

- 健康检查：<http://127.0.0.1:8000/api/health>
- 交互式 API 文档：<http://127.0.0.1:8000/docs>

运行测试：`uv run pytest`

## Ollama 配置（后续问答功能需要）

基础服务（健康检查等）**不需要** Ollama 即可启动。只有调用大模型/嵌入
模型时才需要本地 Ollama 服务（默认 `http://127.0.0.1:11434`）：

```powershell
ollama serve
ollama pull qwen3:1.7b
ollama pull bge-m3
```

模型名、服务地址、数据库路径等统一在 [`backend/config.py`](backend/config.py)
管理，可通过复制 `.env.example` 为 `.env` 后改环境变量覆盖。
若 Ollama 未启动或模型未下载，`get_llm()`/`get_embeddings()` 会给出
中文错误提示（不会自动下载模型）。向量库在空知识库时可正常初始化与读取。

## 项目结构

```text
JLU-RAG/
├── backend/            # FastAPI 后端（api / ingestion / retrieval / services / storage）
├── frontend/           # Vue3 前端（后续开发）
├── data/               # knowledge_base / uploads / chroma / sqlite（自动创建）
├── evaluation/         # 效果评测（后续开发）
├── tests/              # 测试
├── docs/               # API_CONTRACT.md / DEVELOPMENT.md / PROJECT_SPEC.md
├── pyproject.toml      # 依赖与项目配置（uv 管理）
├── .env.example        # 环境变量模板（复制为 .env）
└── start.bat           # 一键启动脚本
```

## 文档导航

- [`docs/PROJECT_SPEC.md`](docs/PROJECT_SPEC.md)：项目定位、技术栈与模块职责
- [`docs/API_CONTRACT.md`](docs/API_CONTRACT.md)：全部接口约定（含 SSE 事件）
- [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)：环境搭建、启动测试与分工建议
