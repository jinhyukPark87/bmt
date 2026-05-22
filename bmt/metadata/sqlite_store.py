import json
import sqlite3
from typing import Any, Dict, Optional


class SqliteMetadataStore:
    def __init__(self, path: str = "bmt_metadata.db"):
        self.path = path

    def init_db(self):
        conn = sqlite3.connect(self.path)
        cur = conn.cursor()
        cur.execute(
            """
        CREATE TABLE IF NOT EXISTS runs (
            run_id TEXT PRIMARY KEY,
            engine TEXT,
            suite TEXT,
            start_time TEXT,
            status TEXT,
            metadata TEXT
        )
        """
        )
        conn.commit()
        conn.close()

    def record_run(self, run_id: str, engine: str, suite: str, start_time: str, status: str = "unknown", metadata: Optional[Dict[str, Any]] = None):
        conn = sqlite3.connect(self.path)
        cur = conn.cursor()
        cur.execute(
            "INSERT OR REPLACE INTO runs (run_id, engine, suite, start_time, status, metadata) VALUES (?,?,?,?,?,?)",
            (run_id, engine, suite, start_time, status, json.dumps(metadata or {})),
        )
        conn.commit()
        conn.close()
