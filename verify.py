"""Run each project's native test suite from a single checkout."""
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent / "projects"
    commands = {
        "BuildPath": ["node", "--test", "tests/schedule.test.mjs"],
        **{name: [sys.executable, "-m", "unittest", "discover", "-s", "tests"]
           for name in ("SignalLedger", "FileBaseline", "MeterWindow")},
    }
    failures = []
    for project, command in commands.items():
        print(f"\n{project}", flush=True)
        try:
            if subprocess.run(command, cwd=root / project).returncode:
                failures.append(project)
        except OSError as exc:
            print(exc, file=sys.stderr)
            failures.append(project)
    if failures:
        print("Failed: " + ", ".join(failures), file=sys.stderr)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
