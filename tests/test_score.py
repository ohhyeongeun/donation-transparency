import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from score import WEIGHTS, grade, ratio_to_score, score_org

class TestScore(unittest.TestCase):
    def test_weights_sum_to_one(self):
        self.assertAlmostEqual(sum(WEIGHTS.values()), 1.0)
    def test_ratio_bands(self):
        self.assertEqual([ratio_to_score(x) for x in (90,85,84,80,65,40,39,0)],
                         [100,100,75,75,50,25,0,0])
    def test_full_coverage(self):
        r = score_org({"areas": {k: 100 for k in WEIGHTS}})
        self.assertEqual(r["coverage"], 1.0); self.assertEqual(r["overall"], 100.0)
    def test_missing_excluded_not_zero(self):
        r = score_org({"areas": {"disclosure": 100, "program_ratio": 90, "audit": 100}})
        self.assertAlmostEqual(r["coverage"], 0.60); self.assertEqual(r["overall"], 100.0)
    def test_below_half_coverage_no_total(self):
        r = score_org({"areas": {"governance": 25, "outcomes": 0}})
        self.assertIsNone(r["overall"]); self.assertIn("판정 보류", grade(r["overall"]))
    def test_rejects_out_of_range(self):
        for bad in (101, -1, float("nan"), float("inf"), "90", True):
            with self.assertRaises(ValueError):
                score_org({"areas": {"disclosure": bad}})
    def test_rejects_unknown_area(self):
        with self.assertRaises(ValueError):
            score_org({"areas": {"unknown": 50}})
    def test_monotonic(self):
        a = score_org({"areas": {k: 50 for k in WEIGHTS}})["overall"]
        b = score_org({"areas": {k: 60 for k in WEIGHTS}})["overall"]
        self.assertLess(a, b)
if __name__ == "__main__":
    unittest.main()
