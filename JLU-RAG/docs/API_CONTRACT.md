# API 接口约定（前后端契约）

> 第一阶段仅真实实现 `GET /api/health`。其余接口已在 `backend/api/` 中
> 注册路由并返回 `501 Not Implemented`，请求/响应结构以本文档为准，
> 后续实现时**不得擅自改字段名**；如需调整，三人先同步本文档再改代码。

服务默认地址：`http://127.0.0.1:8000`，FastAPI 自动文档：`/docs`。

## 接口清单

| 方法 | 接口 | 用途 | 第一阶段状态 |
|---|---|---|---|
| GET | `/api/health` | 健康检查 | ✅ 已实现 |
| POST | `/api/documents/upload` | 上传政策文件 | 501 占位 |
| GET | `/api/documents` | 查看文档 | 501 占位 |
| DELETE | `/api/documents/{document_id}` | 删除文档 | 501 占位 |
| POST | `/api/chat` | 普通问答 | 501 占位 |
| POST | `/api/chat/stream` | 流式问答（SSE） | 501 占位 |
| GET | `/api/sessions` | 查看历史会话 | 501 占位 |
| GET | `/api/sessions/{session_id}` | 查看会话详情 | 501 占位 |
| DELETE | `/api/sessions/{session_id}` | 删除会话 | 501 占位 |
| POST | `/api/retrieval/debug` | 查看检索过程 | 接口已注册，待检索实现 |

## 1. GET /api/health — 健康检查

响应 `200`：

```json
{
  "status": "ok",
  "service": "JLU-RAG",
  "version": "0.1.0",
  "llm_model": "qwen3:1.7b",
  "embedding_model": "bge-m3"
}
```

## 2. POST /api/documents/upload — 上传政策文件

请求：`multipart/form-data`，字段：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| file | file | 是 | 政策文件（PDF/Markdown/TXT，后续按入库模块实现扩展） |
| category | string | 否 | 类别，如 奖学金资助/推免保研/转专业/学籍管理/考试管理/毕业要求 |
| college | string | 否 | 学院名称 |
| year | int | 否 | 发布年份 |
| title | string | 否 | 文档标题，不传则取文件名 |
| source_url | string | 否 | 原文链接 |

响应 `201`（示意）：

```json
{
  "document_id": "doc_20261229_001",
  "title": "吉林大学学生学籍管理规定",
  "chunk_count": 42,
  "knowledge_base_id": "default",
  "index_version": "1"
}
```

## 3. GET /api/documents — 查看文档

查询参数：`knowledge_base_id`（默认 `default`）、`page`、`page_size`。

响应 `200`（示意）：

```json
{
  "items": [
    {
      "document_id": "doc_20261229_001",
      "title": "吉林大学学生学籍管理规定",
      "source": "教务处",
      "source_url": "https://example.jlu.edu.cn/...",
      "category": "学籍管理",
      "year": 2024,
      "chunk_count": 42
    }
  ],
  "total": 1
}
```

## 4. DELETE /api/documents/{document_id} — 删除文档

删除文档及其全部分片与向量，并刷新索引版本。响应 `204`（无内容）
或 `200 {"deleted": true, "document_id": "..."}`，三人实现时统一其一并回写本文档。

## 5. POST /api/chat — 普通问答

请求体（`backend/schemas.py: ChatRequest`）：

```json
{
  "message": "国家奖学金的申请条件是什么？",
  "session_id": null,
  "knowledge_base_id": "default",
  "top_k": 5,
  "filters": {"category": "奖学金资助", "year": 2024}
}
```

响应 `200`（`ChatResponse`）：

```json
{
  "session_id": "sess_xxx",
  "answer": "根据《...》规定，……（基于检索原文回答并注明来源）",
  "sources": [
    {
      "chunk_id": "c1", "document_id": "doc_1",
      "content": "原文片段……", "source": "教务处",
      "source_url": null, "title": "学生奖学金评定办法",
      "page": 3, "section": "第二条", "year": 2024,
      "college": null, "category": "奖学金资助",
      "knowledge_base_id": "default",
      "dense_rank": 1, "bm25_rank": 2, "dense_score": 0.82,
      "bm25_score": 12.3, "rrf_score": 0.031, "rerank_score": 0.94,
      "final_rank": 1
    }
  ],
  "insufficient_evidence": false
}
```

说明：`insufficient_evidence=true` 时 `answer` 应明确告知未找到可靠依据，
不得编造政策内容。

## 6. POST /api/chat/stream — 流式问答（SSE）

请求体同 `/api/chat`。响应头 `Content-Type: text/event-stream`，
每条事件为标准 SSE 两行格式：`event: <类型>` + `data: <JSON>`，以空行分隔。

预留事件类型：

| 事件 | data 字段 | 说明 |
|---|---|---|
| `meta` | `{session_id}` | 会话建立后第一条 |
| `token` | `{content}` | 增量文本片段（可多次） |
| `sources` | `{sources: [...]}` | 引用来源，结构同 `/api/chat` 的 `sources` |
| `debug` | `{...RetrievalDebug}` | 检索调试信息（结构见第 9 节） |
| `done` | `{session_id, insufficient_evidence}` | 流结束 |
| `error` | `{message}` | 出错时发送，随后关闭流 |

示例：

```text
event: meta
data: {"session_id": "sess_xxx"}

event: token
data: {"content": "国家奖学金"}

event: sources
data: {"sources": [{"chunk_id": "c1", "...": "..."}]}

event: done
data: {"session_id": "sess_xxx", "insufficient_evidence": false}
```

## 7. GET /api/sessions — 查看历史会话

响应 `200`（示意）：

```json
{
  "items": [
    {"session_id": "sess_xxx", "title": "国家奖学金申请条件？", "updated_at": "2026-12-29T22:50:00"}
  ],
  "total": 1
}
```

## 8. GET /api/sessions/{session_id} — 查看会话详情

响应 `200`（示意）：

```json
{
  "session_id": "sess_xxx",
  "messages": [
    {"role": "user", "content": "国家奖学金的申请条件是什么？"},
    {"role": "assistant", "content": "根据……"}
  ]
}
```

不存在时返回 `404`。`DELETE /api/sessions/{session_id}` 删除会话及其消息，
响应 `200 {"deleted": true}`（示意）。

## 9. POST /api/retrieval/debug — 查看检索过程

请求体（`RetrievalDebugRequest`）：

```json
{
  "query": "大三可以转专业吗？",
  "history": [{"role": "user", "content": "我是大三学生"}],
  "knowledge_base_id": "default",
  "top_k": 5,
  "filters": {"category": "转专业"}
}
```

响应 `200`：即 `backend/schemas.py: RetrievalResult`，包含
`original_query`、`rewritten_query`、`documents`（`RetrievedDocument` 列表）、
`debug`（含 `expanded_queries`、`filters`、`dense_count`、`bm25_count`、
`fusion_count`、`final_count`、`dense_weight`、`bm25_weight`、
`total_time_ms`、`stage_timings`、`ranking_details`）、`insufficient_evidence`。

## 通用约定

- 错误响应统一为 FastAPI 默认格式：`{"detail": "..."}`，状态码语义不变
  （400 参数错误 / 404 不存在 / 501 尚未实现 / 502 Ollama 等下游不可用）。
- 所有列表类响应后增长时优先保持 `{items, total}` 外形不变。
- 时间字段用 ISO 8601 字符串。
