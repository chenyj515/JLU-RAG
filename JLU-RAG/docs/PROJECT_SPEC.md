# 项目规格说明：吉小智（JLU-RAG）

## 1. 项目定位

面向吉林大学学生的校园政策智能问答与办事辅助系统，覆盖：
奖学金与学生资助、推免保研、转专业、学籍管理、考试管理、毕业要求。

整体流程：用户提问 → 问题处理 → 文档检索 → 相关内容排序 →
大模型生成回答 → 展示答案及政策来源。
后续逐步增加多轮对话、政策版本对比、用户画像、检索过程可视化。

## 2. 技术栈

| 技术 | 用途 |
|---|---|
| Python 3.11 | 后端开发 |
| uv | 项目依赖管理 |
| FastAPI | 后端接口 |
| Vue3 + Element Plus | 前端（后续开发，见 `frontend/`） |
| LangChain | RAG 框架 |
| Ollama | 本地大模型服务（默认 `http://127.0.0.1:11434`） |
| qwen3:1.7b | 生成模型 |
| bge-m3 | 文本嵌入模型 |
| ChromaDB | 向量数据库 |
| BM25 + jieba | 关键词检索 |
| SQLite | 历史记录存储 |
| Pydantic | 数据结构校验 |
| pytest | 测试 |

## 3. 目录与模块职责

```text
JLU-RAG/
├── backend/
│   ├── main.py              # FastAPI 入口：注册路由、启动初始化
│   ├── config.py            # 统一配置（模型/地址/路径），禁止硬编码绝对路径
│   ├── schemas.py           # 公共数据结构（三人共同遵守的契约）
│   ├── api/                 # HTTP 接口层（health/chat/documents/history）
│   ├── ingestion/           # 文档加载 -> 切分 -> 索引构建
│   ├── retrieval/           # 改写/过滤/稠密/BM25/混合/RRF/重排/统一入口
│   ├── services/            # llm_service、prompt_service、chat_service
│   └── storage/             # vector_store（Chroma）、database（SQLite）
├── frontend/                # Vue3 前端（后续阶段）
├── data/                    # knowledge_base 原始文件 / uploads 上传 / chroma 向量 / sqlite 数据库
├── evaluation/              # 评测集与指标（后续阶段）
├── tests/                   # 自动化测试
└── docs/                    # API_CONTRACT / DEVELOPMENT / PROJECT_SPEC
```

## 4. 公共数据结构（backend/schemas.py）

- `ChatMessage`：`role`（仅 `user`/`assistant`）、`content`
- `DocumentChunk`：片段文本 + 来源（source/source_url/title/page/section）
  + 元数据（year/college/category）+ `knowledge_base_id`
- `RetrievedDocument`：继承 `DocumentChunk`，增加 dense/bm25 的 rank 与 score、
  `rrf_score`、`rerank_score`、`final_rank`（均可为空）
- `RetrievalDebug`：扩展查询、过滤条件、各阶段数量/权重/耗时/排名细节
- `RetrievalResult`：原问题、改写后问题、文档列表、debug、证据是否不足

## 5. 基础服务接口（已落地）

- `storage/vector_store.py`：`get_vector_store()`、`get_all_chunks()`、
  `get_index_version()`（空库可正常初始化/读取）
- `services/llm_service.py`：`get_llm()`（ChatOllama）、`get_embeddings()`
  （OllamaEmbeddings）；Ollama 不可用时给出清晰中文提示，不自动下载模型
- `retrieval/retrieval_service.py`：统一 `retrieve()` 接口签名（算法待实现）

## 6. 阶段划分

- **第一阶段（当前）**：工程骨架、公共配置/结构、基础接口、健康检查、文档约定
- 后续：文档入库与混合检索、问答生成（含流式）、历史会话、前端与画像等
