import os
import shutil
from typing import Dict


class S3Uploader:
    def __init__(self, config: Dict, dry_run: bool = True):
        self.config = config or {}
        self.dry_run = dry_run

    def upload_file(self, path: str, bucket: str = None, key: str = None):
        # For Phase 1 we implement a dry-run / local copy behavior.
        if self.dry_run:
            print(f"[s3] dry-run upload: {path} -> s3://{bucket}/{key}")
            return True
        # TODO: implement boto3 upload
        raise NotImplementedError("S3 upload not implemented in Phase 1")

    def upload_directory(self, directory: str, run_id: str):
        # Walk and attempt to upload each file (dry-run prints)
        bucket = self.config.get("bucket")
        prefix = self.config.get("prefix", "bmt")
        for root, _, files in os.walk(directory):
            for f in files:
                full = os.path.join(root, f)
                rel = os.path.relpath(full, directory)
                key = f"{prefix}/{run_id}/{rel.replace('\\\\', '/') }"
                self.upload_file(full, bucket=bucket, key=key)
