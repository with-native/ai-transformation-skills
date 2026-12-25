"""Run with: python3 -m unittest discover -s tests"""
import copy
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ranker = load("skills/pick-first-workflow/scripts/rank_workflows.py")
case = load("skills/business-case/scripts/business_case.py")
process = load("skills/map-department/scripts/analyze_process.py")

ROW = dict(workflow="A", owner="B", volume_month="100", minutes_each="30", ai_share="0.5", cost_per_hour="60", cash_year="0",
           error_rate="0", cost_per_error="0", share_prevented="0", rules="4", inputs="4", access="4", owner_score="4", exceptions="4")
CASE = dict(workflow="A", volume_month=1000, minutes_each=30, cost_per_hour=60, ai_share=0.5, freed_hours_used=1, review_minutes_each=0,
            cash_year=0, errors_avoided_year=0, one_time_costs={"build": 60000}, monthly_costs={"software": 5000}, adoption=[0] * 2 + [1] * 10)


class Ranking(unittest.TestCase):
    def setUp(self):
        self.ranked, self.unranked = ranker.rank(ranker.read(ROOT / "tests/fixtures/roi-map.csv"))

    def test_matches_the_published_department_roi_map(self):
        self.assertEqual(sum(r["hours_year"] for r in self.ranked), 28090)
        self.assertEqual(round(sum(r["total_year"] for r in self.ranked) / 1e6, 2), 1.92)
        build = [r for r in self.ranked if r["group"] == "Build now"]
        self.assertEqual(len(build), 4)
        self.assertEqual(sum(r["hours_year"] for r in build), 18680)
        self.assertEqual(round(sum(r["total_year"] for r in build) / 1e6, 2), 1.06)
        self.assertEqual(self.unranked, [])

    def test_valuable_but_not_ready_is_not_first(self):
        by_value = sorted(self.ranked, key=lambda r: -r["total_year"])
        self.assertEqual(by_value[1]["group"], "Fix access first")

    def test_a_missing_number_is_not_ranked_or_guessed(self):
        ranked, unranked = ranker.rank([{**ROW, "minutes_each": ""}])
        self.assertEqual((ranked, unranked[0]["missing"]), ([], ["minutes_each"]))

    def test_unknown_cash_and_errors_are_flagged(self):
        ranked, _ = ranker.rank([{**ROW, "cash_year": "", "error_rate": ""}])
        self.assertEqual(ranked[0]["left_out"], ["cash", "errors"])
        self.assertIn("not counted", ranker.render(ranked, [], 1, 1))

    def test_zero_volume_is_worth_nothing(self):
        self.assertEqual(ranker.rank([{**ROW, "volume_month": "0"}])[0][0]["total_year"], 0)

    def test_percentages_and_currency_are_read(self):
        ranked, _ = ranker.rank([{**ROW, "ai_share": "50%", "cost_per_hour": "$60"}])
        self.assertEqual(ranked[0]["time_value"], 18000)

    def test_bad_values_are_refused(self):
        for bad in ({"ai_share": "60"}, {"rules": "7"}, {"volume_month": "lots"}, {"volume_month": "-1"}, {"volume_month": "nan"}, {"workflow": ""}):
            with self.subTest(bad), self.assertRaises(ValueError):
                ranker.rank([{**ROW, **bad}])


class BusinessCase(unittest.TestCase):
    def test_the_arithmetic_by_hand(self):
        # 1,000 x 0.5 = 500 items, 250 hours, $15,000 a month for 10 months. Costs: 60,000 + 12 x 5,000.
        r = case.run(CASE)
        self.assertEqual((r["value"], r["cost"], r["net"], r["return"], r["hours_freed"]), (150000, 120000, 30000, 0.25, 2500))
        # -60,000 - 10,000, then +10,000 a month from month 3: zero after 7 more months.
        self.assertEqual(r["payback_month"], 9)

    def test_review_time_is_a_cost(self):
        self.assertEqual(case.run({**CASE, "review_minutes_each": 6})["cost"], 120000 + 500 * 6 / 60 * 60 * 10)

    def test_hours_with_no_use_are_worth_nothing(self):
        r = case.run({**CASE, "freed_hours_used": 0})
        self.assertEqual((r["value"], r["payback_month"]), (0, None))

    def test_worst_is_worse_than_best(self):
        r = case.build(CASE)
        self.assertLess(r["Worst case"]["net"], r["Expected"]["net"])
        self.assertLess(r["Expected"]["net"], r["Best case"]["net"])
        self.assertIn("starting points", case.render(CASE, r))

    def test_missing_or_unrealistic_input_is_refused(self):
        for change in ({"review_minutes_each": None}, {"adoption": [1] * 12}, {"adoption": [0.5] * 3}, {"ai_share": 5},
                       {"monthly_costs": {}}, {"one_time_costs": {"build": None}}, {"volume_month": "100"}, {"scenarios": {}}, {"scenarios": {"x": {"value": 1}}}):
            with self.subTest(change), self.assertRaises(ValueError):
                case.build({**copy.deepcopy(CASE), **change})

    def test_a_long_delay_does_not_crash(self):
        self.assertIsNone(case.run(CASE, delay_months=40)["payback_month"])

    def test_cash_only_leaves_staff_time_out(self):
        # 10 months of $10,000 cash, less 60,000 and 12 x 5,000. Then +5,000 a month: zero at month 16.
        r = case.run({**CASE, "cash_year": 120000, "review_minutes_each": 6})
        self.assertEqual((r["cash_net"], r["cash_payback_month"]), (-20000, 16))
        self.assertIsNone(case.run(CASE)["cash_payback_month"])

    def test_a_draft_lists_every_gap(self):
        filled, gaps = case.fill_gaps({**CASE, "review_minutes_each": None, "monthly_costs": {"software": 5000, "model_usage": None}, "adoption": None})
        self.assertEqual(gaps[:2], ["review_minutes_each", "monthly_costs, model_usage"])
        self.assertIn("full use from month 1", gaps[2])
        text = case.render(filled, case.build(filled, full_from_start=True), gaps)
        self.assertTrue(text.startswith("**Incomplete. Not ready for a decision.**"))
        self.assertEqual(case.fill_gaps(CASE), (CASE, []))

    def test_a_draft_still_refuses_wrong_values(self):
        filled, _ = case.fill_gaps({**CASE, "ai_share": 5})
        with self.assertRaises(ValueError):
            case.build(filled)

    def test_the_blank_template_is_refused(self):
        with self.assertRaises(ValueError):
            case.build(__import__("json").loads((ROOT / "skills/business-case/assets/case-template.json").read_text()))


class Process(unittest.TestCase):
    STEPS = {"process": "P", "steps": [
        {"name": "Open", "owner": "Clerk", "system": "ERP", "type": "work", "time": "10m"},
        {"name": "Wait for buyer", "owner": "Buyer", "type": "wait", "time": "2d"},
        {"name": "Fix", "owner": "Clerk", "system": "ERP", "type": "rework", "time": 30}]}

    def test_totals_waits_and_handoffs(self):
        r = process.analyze(self.STEPS)
        self.assertEqual((r["elapsed_minutes"], r["work_minutes"], r["wait_minutes"], r["rework_minutes"]), (1000, 10, 960, 30))
        self.assertEqual((len(r["handoffs"]), r["systems"], r["longest_waits"][0]["name"]), (2, ["ERP"], "Wait for buyer"))
        self.assertIn("2.1 working days", process.render(r))

    def test_unknown_time_is_reported(self):
        data = copy.deepcopy(self.STEPS)
        data["steps"][1]["time"] = None
        r = process.analyze(data)
        self.assertEqual(r["missing_times"], [2])
        self.assertIn("Not complete", process.render(r))

    def test_all_times_unknown_does_not_crash(self):
        self.assertIn("not known yet", process.render(process.analyze({"steps": [{"name": "A", "owner": "B", "type": "work", "time": None}]})))

    def test_bad_input_is_refused(self):
        for bad in ({}, {"steps": []}, [], {"steps": [{"name": "A", "owner": "B", "type": "nap", "time": 1}]},
                    {"steps": [{"name": "A", "owner": "B", "type": "work", "time": "soon"}]}, {"steps": [{"owner": "B", "type": "work"}]}):
            with self.subTest(bad), self.assertRaises(ValueError):
                process.analyze(bad)


class CommandLine(unittest.TestCase):
    def test_errors_are_plain_and_exit_1(self):
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad.json"
            bad.write_text("not json")
            for script in ("map-department/scripts/analyze_process.py", "business-case/scripts/business_case.py", "pick-first-workflow/scripts/rank_workflows.py"):
                done = subprocess.run([sys.executable, str(ROOT / "skills" / script), str(bad)], capture_output=True, text=True)
                self.assertEqual(done.returncode, 1, script)
                self.assertNotIn("Traceback", done.stderr)

    def test_the_ranking_never_overwrites_its_input(self):
        source = ROOT / "tests/fixtures/roi-map.csv"
        before = source.read_bytes()
        done = subprocess.run([sys.executable, str(ROOT / "skills/pick-first-workflow/scripts/rank_workflows.py"), str(source), "--csv", str(source)], capture_output=True)
        self.assertEqual((done.returncode, source.read_bytes()), (1, before))


if __name__ == "__main__":
    unittest.main()
