"""Command line entry point for Arcus."""

from __future__ import annotations

import argparse
import sys

from arcus.pipeline import Pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="arcus")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="Run a pipeline definition")
    run.add_argument("definition", help="Path to a pipeline YAML file")
    run.add_argument("--dry-run", action="store_true", help="Validate without executing")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "run":
        try:
            pipeline = Pipeline.from_yaml(args.definition)
        except (OSError, ValueError) as exc:
            print(f"arcus: invalid configuration: {exc}", file=sys.stderr)
            return 2
        if not args.dry_run:
            pipeline.run()
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
