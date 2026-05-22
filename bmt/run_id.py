import uuid
from datetime import datetime


class RunID:
    @staticmethod
    def generate() -> str:
        ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        return f"run-{ts}-{uuid.uuid4().hex[:8]}"
