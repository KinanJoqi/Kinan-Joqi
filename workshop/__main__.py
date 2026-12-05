import argparse
import json
import sys
from pathlib import Path

from .rehearse import rehearse, verify


def main():
    parser = argparse.ArgumentParser(description="Rehearse, cross-check and verify a local release scenario")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("run")
    build.add_argument("scenario", type=Path)
    build.add_argument("output", type=Path)
    sub.add_parser("verify").add_argument("bundle", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "verify":
            return verify(args.bundle)
        print(json.dumps(rehearse(args.scenario, args.output), indent=2))
    except (OSError, ValueError, OverflowError) as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
