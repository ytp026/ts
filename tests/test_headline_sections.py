import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(page):
    return (ROOT / page).read_text(encoding="utf-8")


class HeadlineSectionTests(unittest.TestCase):
    def test_homepage_headline_kpis_and_reviewer_tour(self):
        html = read("index.html")
        for marker in [
            'id="headline-numbers"',
            'id="kpi-gross"',
            'id="kpi-capacity"',
            'id="kpi-mover"',
            'id="data-quality-note"',
            'id="reviewer-tour"',
            'id="hero-weekly-gross"',
            "broadway-weekly-data.json",
        ]:
            self.assertIn(marker, html)

    def test_homepage_feedback_goes_to_issues_not_personal_email(self):
        html = read("index.html")
        self.assertIn("https://github.com/ytp026/ts/issues", html)
        self.assertNotIn("mailto:", html)

    def test_history_real_gross_chart(self):
        html = read("history.html")
        for marker in [
            'id="real-gross"',
            'id="real-gross-chart"',
            'id="real-gross-note"',
            "history-dashboard-data.json",
            "CUUR0000SA0",
        ]:
            self.assertIn(marker, html)

    def test_models_calibration_and_honest_snapshot_wording(self):
        html = read("models.html")
        for marker in [
            'id="calibration"',
            'id="cal-brier"',
            'id="cal-segment"',
            'id="cal-base"',
            "frozen snapshot",
            "rescored and monitored weekly",
        ]:
            self.assertIn(marker, html)
        # The ML weekly workflow is enabled; the page must claim weekly rescoring/monitoring but not weekly retraining on new data.
        for stale_claim in [
            "weekly retraining on new data",
            "Every week the model is retrained",
            "Weekly retraining",
            "retrained weekly",
        ]:
            self.assertNotIn(stale_claim, html)


if __name__ == "__main__":
    unittest.main()
