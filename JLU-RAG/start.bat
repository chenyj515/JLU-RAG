@echo off
chcp 65001 >nul
setlocal
cd /d %~dp0
echo JLU-RAG starting at http://127.0.0.1:8000  (docs: http://127.0.0.1:8000/docs)
echo Health check: http://127.0.0.1:8000/api/health
uv run uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
endlocal
