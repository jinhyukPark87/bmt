import argparse
import json
import sys
from datetime import datetime

from bmt.config import ConfigLoader
from bmt.run_id import RunID
from bmt.metadata.sqlite_store import SqliteMetadataStore
from bmt.s3.uploader import S3Uploader
from bmt.report.markdown import MarkdownReportGenerator
from bmt.engine.runner import ScenarioEngine


def main(argv=None):
    parser = argparse.ArgumentParser(prog="bmt")
    sub = parser.add_subparsers(dest="cmd")

    runp = sub.add_parser("run", help="Execute a run")
    runp.add_argument("--engine", required=True, help="engine adapter to use (redshift, aurora, pg, oracle, mysql)")
    runp.add_argument("--suite", required=True, help="suite id")
    runp.add_argument("--dry-run", action="store_true", help="do not perform destructive actions; simulate flow")

    args = parser.parse_args(argv)

    if args.cmd == "run":
        cfg = ConfigLoader.load()
        run_id = RunID.generate()
        start = datetime.utcnow().isoformat() + "Z"

        store = SqliteMetadataStore(cfg.get("metadata_db", "bmt_metadata.db"))
        store.init_db()
        store.record_run(run_id, args.engine, args.suite, start, status="started")

        uploader = S3Uploader(cfg.get("s3", {}), dry_run=args.dry_run)
        reporter = MarkdownReportGenerator()

        engine = ScenarioEngine(engine_name=args.engine, config=cfg, dry_run=args.dry_run)
        result = engine.run(run_id=run_id, suite=args.suite)

        # persist artifacts locally and optionally upload
        reporter.generate(run_id, args.engine, args.suite, result, output_dir=cfg.get("evidence_dir", "evidence"))
        if not args.dry_run:
            uploader.upload_directory(cfg.get("evidence_dir", "evidence"), run_id)

        store.record_run(run_id, args.engine, args.suite, start, status="completed", metadata=result)

        print(json.dumps({"run_id": run_id, "status": "completed", "engine": args.engine}))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
