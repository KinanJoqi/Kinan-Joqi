import json
import tempfile
import unittest
from pathlib import Path

from workshop.power import power_curve
from workshop.rehearse import rehearse, verify


class WorkshopTests(unittest.TestCase):
    def test_triangular_job(self):
        points, wh = power_curve([dict(id="a",start=0,finish=2)], {"a":3600}, 0, "2026-01-01T00:00:00Z")
        self.assertEqual([x[1] for x in points], [0,3600,0])
        self.assertEqual(wh, 1)

    def test_two_runs_and_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            a,b = (Path(tmp) / s for s in ("a","b"))
            scenario = Path("scenarios/release-night.json")
            result = rehearse(scenario,a)
            self.assertEqual(result["duration_seconds"],75)
            self.assertEqual(result["authentication_alerts"],1)
            rehearse(scenario,b)
            self.assertEqual((a/"baseline.json").read_bytes(),(b/"baseline.json").read_bytes())
            self.assertEqual(verify(a),0)
            (a/"results"/"summary.json").write_text("{}")
            self.assertEqual(verify(a),1)
            with self.assertRaises(ValueError):
                rehearse(scenario,a)

    def test_failed_run_has_no_published_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "scenario.json"
            obj = json.loads(Path("scenarios/release-night.json").read_text())
            obj["watts"] = {}
            path.write_text(json.dumps(obj))
            with self.assertRaises(ValueError):
                rehearse(path, Path(tmp)/"bad")
            self.assertFalse((Path(tmp)/"bad").exists())
