import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from .power import power_curve

PROJECTS = Path(__file__).resolve().parents[1] / "projects"


def native(project, cmd, accepted=(0,)):
    result = subprocess.run(cmd, cwd=PROJECTS / project, text=True, capture_output=True)
    if result.returncode not in accepted:
        raise ValueError(f"{project}: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def rehearse(scenario_path, output):
    scenario = json.loads(scenario_path.read_text(encoding="utf-8"))
    fields = {"tasks","watts","idle_watts","start","auth_events"}
    if not isinstance(scenario, dict) or set(scenario) != fields or not isinstance(scenario["auth_events"], list):
        raise ValueError("scenario requires tasks, watts, idle_watts, start and auth_events")
    output = output.absolute()
    if output.exists():
        raise ValueError("choose a new output directory")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        tmp = Path(tmp)
        stage = tmp / "bundle"
        payload = stage / "results"
        payload.mkdir(parents=True)
        tasks = tmp / "tasks.json"
        dump(tasks, scenario["tasks"])
        schedule = json.loads(native("BuildPath", ["node","cli.mjs",str(tasks)]))
        dump(payload / "schedule.json", schedule)
        curve, expected = power_curve(schedule["tasks"], scenario["watts"], scenario["idle_watts"], scenario["start"])
        meter = payload / "power.csv"
        with meter.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["at","watts"])
            writer.writerows(curve)
        energy = json.loads(native("MeterWindow", [sys.executable,"meter.py",str(meter),
                                                    "--max-gap",str(schedule["duration"])]))
        dump(payload / "energy.json", energy)
        actual = sum(row["import_wh"] for row in energy["hours"])
        # MeterWindow rounds each UTC bucket to six fractional digits.
        if abs(actual - float(expected)) > len(energy["hours"]) * 0.00000051:
            raise ValueError("independent integral disagrees with meter report")
        events = tmp / "auth.jsonl"
        events.write_text("".join(json.dumps(obj) + "\n" for obj in scenario["auth_events"]), encoding="utf-8")
        cli = [sys.executable,"ledger.py","--db",str(tmp / "ledger.sqlite")]
        imports = json.loads(native("SignalLedger", [*cli,"ingest",str(events)]))
        alerts = [json.loads(row) for row in native("SignalLedger", [*cli,"alerts"]).splitlines()]
        dump(payload / "authentication.json", {"import":imports,"alerts":alerts})
        summary = {"duration_seconds":schedule["duration"],"samples":len(curve),"expected_wh":str(expected),
                   "observed_wh":actual,"authentication_alerts":len(alerts)}
        dump(payload / "summary.json", summary)
        manifest = stage / "baseline.json"
        native("FileBaseline",[sys.executable,"baseline.py","capture",str(payload),str(manifest)])
        native("FileBaseline",[sys.executable,"baseline.py","compare",str(payload),str(manifest)])
        os.rename(stage, output)
    return summary


def verify(bundle):
    proc = subprocess.run([sys.executable,"baseline.py","compare",str(bundle.resolve() / "results"),
                           str(bundle.resolve() / "baseline.json")], cwd=PROJECTS / "FileBaseline")
    return proc.returncode
