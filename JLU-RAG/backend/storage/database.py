"""SQLite 存储访问（历史会话等）。

第一阶段仅提供连接与建表脚手架，表结构由负责历史记录的成员按
docs/API_CONTRACT.md 的会话接口约定补充完善。
"""

import sqlite3
from pathlib import Path

from backend.config import settings


def get_connection() -> sqlite3.Connection:
    """获取 SQLite 连接（自动创建目录，行结果按字典风格访问）。"""
    settings.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(settings.sqlite_path))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """初始化数据库：创建会话相关表（初版骨架，可由负责人扩展字段）。"""
    settings.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                title TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                updated_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL REFERENCES sessions(session_id),
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        conn.commit()
