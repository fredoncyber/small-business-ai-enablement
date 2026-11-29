import csv
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pilot_analysis import analyze_trials, analyze_csv, REQUIRED


def trial(mode="manual", **changes):
    row = dict(zip(REQUIRED, ["P1", mode, "S1", "1" if mode == "manual" else "2",
                             "30" if mode == "manual" else "15", "8", "10", "1",
                             "yes", "yes", "no", ""]))
    row.update(changes)
    return row


class TestPilot(unittest.TestCase):
    def test_matched_results(self):
        result = analyze_trials([trial(), trial("assisted")])
        self.assertEqual(result["matched_pairs"], 1)
        self.assertEqual(result["time_reduction_percent"], 50)
        self.assertEqual(result["modes"]["assisted"]["mean_first_pass_quality"], 8)
        self.assertEqual(result["modes"]["assisted"]["approval_rate_percent"], 100)
        self.assertFalse(result["any_adverse_event"])

    def test_regression_and_incident(self):
        result = analyze_trials([trial(), trial("assisted", minutes_including_review="40",
                                  release_approved_yes_no="no", adverse_event_yes_no="yes")])
        self.assertEqual(result["net_minutes_saved"], -10)
        self.assertEqual(result["assisted_slower_pairs"], 1)
        self.assertTrue(result["any_adverse_event"])
        self.assertEqual(result["modes"]["assisted"]["approval_rate_percent"], 0)

    def test_zero_baseline(self):
        self.assertIsNone(analyze_trials([trial(minutes_including_review="0"),
                                         trial("assisted")])["time_reduction_percent"])

    def test_invalid_pairs(self):
        for rows in ([], [trial()], [trial(), trial()],
                     [trial(), trial("assisted", order="1")],
                     [trial(), trial("assisted", scenario_code="different")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                analyze_trials(rows)

    def test_invalid_fields(self):
        for field, value in (("minutes_including_review", "nan"),
                             ("first_pass_score_0_to_10", "11"),
                             ("correction_count", "1.5"), ("independent_yes_no", ""),
                             ("adverse_event_yes_no", "maybe"), ("order", "0")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                analyze_trials([trial(), trial("assisted", **{field: value})])

    def test_actual_csv_schema(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "trials.csv"
            with p.open("w", newline="", encoding="utf-8-sig") as handle:
                writer = csv.DictWriter(handle, fieldnames=REQUIRED)
                writer.writeheader()
                writer.writerows([trial(), trial("assisted")])
            self.assertEqual(analyze_csv(p)["net_minutes_saved"], 15)
            p.write_text("wrong,header\n1,2\n")
            with self.assertRaises(ValueError):
                analyze_csv(p)

    def test_repository_template(self):
        template = Path(__file__).resolve().parents[1] / "templates/community_pilot_trials.csv"
        with template.open(newline="", encoding="utf-8") as handle:
            self.assertEqual(tuple(csv.reader(handle).__next__()), REQUIRED)
        with self.assertRaisesRegex(ValueError, "No pilot trials"):
            analyze_csv(template)
