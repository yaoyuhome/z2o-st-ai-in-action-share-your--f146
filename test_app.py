"""Unit tests for AI in Action (@SuperteamUA) multi-agent guardrails & workflow toolkit."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

import app


class TestAIInActionToolkit(unittest.TestCase):
    def test_all_five_workflows_have_high_craft_prompt_contracts(self) -> None:
        self.assertEqual(len(app.WORKFLOWS), 5)
        for wf in app.WORKFLOWS:
            res = app.lint_prompt_contract(wf.prompt_contract)
            self.assertGreaterEqual(
                res["score"],
                95,
                f"Workflow {wf.id} prompt contract scored {res['score']} (<95): {res['missing']}",
            )
            self.assertGreater(wf.baseline_hours_per_week, wf.ai_hours_per_week)
            for name, url in wf.tools:
                self.assertTrue(name)
                self.assertTrue(url.startswith("https://"))

    def test_zero_token_pregate_blocks_zombies_dogpiles_and_no_bounty(self) -> None:
        ok = app.pregate_evaluate(
            days_since_last_push=12,
            competing_submissions=1,
            has_static_signal=True,
            cash_eligible=True,
        )
        self.assertTrue(ok["passed"])
        self.assertEqual(ok["action"], "INVOKE_AI_SANDBOX")
        self.assertEqual(ok["tokens_saved_estimate"], 0)

        blocked = app.pregate_evaluate(
            days_since_last_push=240,
            competing_submissions=15,
            has_static_signal=False,
            cash_eligible=False,
            requires_unavailable_gate=True,
        )
        self.assertFalse(blocked["passed"])
        self.assertEqual(blocked["action"], "ZERO_TOKEN_SKIP")
        self.assertGreater(blocked["tokens_saved_estimate"], 0)
        self.assertEqual(len(blocked["reasons"]), 5)

    def test_opportunity_scorer_clamps_and_tiers_cleanly(self) -> None:
        s_tier = app.score_opportunity(36, 22, 20, 14)
        self.assertEqual(s_tier["score_total"], 92.0)
        self.assertIn("S-Tier", s_tier["tier"])

        skip = app.score_opportunity(5, 10, 8, 5)
        self.assertEqual(skip["score_total"], 28.0)
        self.assertIn("Skip", skip["tier"])

        clamped = app.score_opportunity(999, 999, 999, 999)
        self.assertEqual(clamped["score_total"], 100.0)

    def test_prompt_linter_distinguishes_weak_vs_production_contracts(self) -> None:
        weak = app.lint_prompt_contract("Write a cool app for me.")
        self.assertEqual(weak["grade"], "D")
        self.assertLess(weak["score"], 30)

        strong = app.lint_prompt_contract(app.WORKFLOWS[0].prompt_contract)
        self.assertEqual(strong["grade"], "A+")
        self.assertEqual(strong["score"], 100)

    def test_roi_simulator_and_playbook_export(self) -> None:
        roi = app.simulate_pregate_roi(weekly_targets=100, pregate_filter_pct=60.0)
        self.assertEqual(roi["zero_token_skips_per_week"], 60)
        self.assertEqual(roi["ai_runs_per_week"], 40)
        self.assertGreater(roi["tokens_saved_per_week"], 0)
        self.assertGreater(roi["workflow_hours_saved_per_week"], 30.0)

        md = app.export_markdown_playbook()
        self.assertIn("@SuperteamUA", md)
        self.assertIn("0-Token Pre-Gate", md)

    def test_cli_entrypoints_execute_cleanly(self) -> None:
        script = str(Path(__file__).resolve().parent / "app.py")
        p1 = subprocess.run([sys.executable, script, "--score", "34", "24", "20", "14"], capture_output=True, text=True, check=True)
        d1 = json.loads(p1.stdout)
        self.assertEqual(d1["score_total"], 92.0)

        p2 = subprocess.run([sys.executable, script, "--roi", "--weekly-targets", "100"], capture_output=True, text=True, check=True)
        d2 = json.loads(p2.stdout)
        self.assertEqual(d2["weekly_targets"], 100)


if __name__ == "__main__":
    unittest.main()
