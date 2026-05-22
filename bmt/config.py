import json
import os
from typing import Any, Dict


class ConfigLoader:
    @staticmethod
    def load(path: str = None) -> Dict[str, Any]:
        # simple loader: prefer JSON at bmt_config.json, otherwise defaults
        cfg_path = path or os.environ.get("BMT_CONFIG") or "bmt_config.json"
        if os.path.exists(cfg_path):
            with open(cfg_path, "r", encoding="utf-8") as f:
                return json.load(f)
        # defaults
        return {
            "metadata_db": "bmt_metadata.db",
            "s3": {"bucket": "my-bmt-evidence", "prefix": "bmt"},
            "evidence_dir": "evidence",
        }
