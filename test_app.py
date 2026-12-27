"""Unit tests for AI Workflow OS (app.py)."""

import io
import json
import unittest
from contextlib import redirect_stdout

import app


class TestWorkflowLibrary(unittest.TestCase):
    def test_covers_all_six_bounty_scope_areas(self) -> None:
        expected_categories = {
            "AI for Content Creation",
            "AI for Project Building",
            "AI for Personal Growth",
            "AI Tools & Setups",
            "AI Strategies & Tips",
            "What's Next",
        }
        actual_categories = {wf.category for wf in app.WORKFLOW_LIBRARY}
        self.assertEqual(actual_categories, expected_categories)

    def test_all_workflows_have_valid_prompts_tools_and_steps(self) -> None:
        for wf in app.WORKFLOW_LIBRARY:
            self.assertGreater(wf.baseline_hours_per_week, wf.ai_hours_per_week)
            self.assertGreaterEqual(len(wf.tools), 2)
            self.assertGreaterEqual(len(wf.steps), 2)
            self.assertGreaterEqual(len(wf.pitfalls), 3)
            self.assertGreaterEqual(len(wf.replication_checklist), 3)
            for tool in wf.tools:
                self.assertTrue(tool.url.startswith("https://"))
            # Every built-in template itself should pass high prompt craft standards
            eval_result = app.evaluate_prompt_craft(wf.prompt_template)
            self.assertGreaterEqual(
                eval_result.score,
                90,
                f"Built-in prompt for {wf.id} scored {eval_result.score}: {eval_result.suggestions}",
            )


class TestROICalculations(unittest.TestCase):
    def test_single_workflow_roi_math(self) -> None:
        wf = app.get_workflow("solana_ship_sprint")
        roi = app.calculate_workflow_roi(wf, hourly_rate_usd=60.0)
        # 15.0 - 5.0 = 10.0 hrs/wk saved
        self.assertEqual(roi.weekly_hours_saved, 10.0)
        self.assertEqual(roi.annual_hours_saved, 520.0)
        self.assertEqual(roi.time_reduction_pct, 66.7)
        # Claude ($20) + Git ($0) = $20/mo
        self.assertEqual(roi.monthly_tool_cost_usd, 20.0)
        self.assertGreater(roi.net_monthly_value_usd, 2500.0)
        self.assertGreater(roi.roi_pct, 10000.0)
        self.assertLess(roi.payback_days, 1.0)

    def test_stack_simulation_deduplicates_shared_subscriptions(self) -> None:
        # Both workflows use Claude ($20/mo), so deduplication should save $20/mo
        sim = app.simulate_weekly_stack(
            ["content_repurpose_engine", "solana_ship_sprint"],
            hourly_rate_usd=50.0,
            team_size=1,
        )
        self.assertEqual(sim.gross_monthly_tool_cost_usd, 60.0)  # (20+20) + (20+0)
        self.assertEqual(sim.deduplicated_monthly_tool_cost_usd, 40.0)  # Perplexity + Claude
        self.assertEqual(sim.monthly_subscription_savings_usd, 20.0)
        self.assertEqual(sim.weekly_hours_saved, 15.8)

    def test_team_size_scales_hours_and_costs(self) -> None:
        solo = app.simulate_weekly_stack(["solana_ship_sprint"], hourly_rate_usd=50.0, team_size=1)
        team = app.simulate_weekly_stack(["solana_ship_sprint"], hourly_rate_usd=50.0, team_size=3)
        self.assertAlmostEqual(team.weekly_hours_saved, solo.weekly_hours_saved * 3, places=2)
        self.assertAlmostEqual(
            team.deduplicated_monthly_tool_cost_usd,
            solo.deduplicated_monthly_tool_cost_usd * 3,
            places=2,
        )

    def test_validation_errors(self) -> None:
        with self.assertRaises(ValueError):
            app.get_workflow("nonexistent_workflow")
        with self.assertRaises(ValueError):
            app.simulate_weekly_stack([], hourly_rate_usd=50.0)
        with self.assertRaises(ValueError):
            app.simulate_weekly_stack(["solana_ship_sprint"], hourly_rate_usd=-10.0)
        with self.assertRaises(ValueError):
            app.simulate_weekly_stack(["solana_ship_sprint"], team_size=0)


class TestPromptCraftAndRendering(unittest.TestCase):
    def test_prompt_linter_distinguishes_weak_and_strong_prompts(self) -> None:
        weak = app.evaluate_prompt_craft("Write a thread about Solana.")
        strong = app.evaluate_prompt_craft(
            "<role>You are a senior Solana developer advocate.</role>\n"
            "<context>Audience: Rust builders. Goal: Explain compressed NFTs.</context>\n"
            "<constraints>Do not use hype buzzwords. Max 250 chars per post.</constraints>\n"
            "<output_format>Return JSON with keys: hook, posts[].</output_format>\n"
            "<verification>Before finalizing, verify all RPC method names.</verification>"
        )
        self.assertLess(weak.score, 40)
        self.assertEqual(weak.grade, "D")
        self.assertGreaterEqual(len(weak.suggestions), 4)
        self.assertEqual(strong.score, 100)
        self.assertEqual(strong.grade, "A+")
        self.assertEqual(len(strong.suggestions), 0)

    def test_empty_prompt_raises(self) -> None:
        with self.assertRaises(ValueError):
            app.evaluate_prompt_craft("   ")

    def test_render_prompt_success_and_missing_vars(self) -> None:
        rendered = app.render_prompt(
            "solana_ship_sprint",
            {
                "project_name": "SolWatch CLI",
                "stack": "Python 3",
                "requirements": "Track validator uptime.",
            },
        )
        self.assertIn("SolWatch CLI", rendered)
        self.assertIn("Track validator uptime.", rendered)

        with self.assertRaises(ValueError):
            app.render_prompt("solana_ship_sprint", {"project_name": "SolWatch CLI"})


class TestExportsAndCLI(unittest.TestCase):
    def test_markdown_and_json_exports(self) -> None:
        sim = app.simulate_weekly_stack(["content_repurpose_engine", "local_first_agent_hub"])
        md = app.export_stack_playbook_md(sim)
        self.assertIn("# Personal AI Workflow Playbook", md)
        self.assertIn("Research-to-Multi-Format Content Engine", md)
        self.assertIn("Connected Tool Stack", md)

        raw_json = app.export_report_json(sim)
        parsed = json.loads(raw_json)
        self.assertEqual(len(parsed["workflow_ids"]), 2)
        self.assertEqual(parsed["deduplicated_monthly_tool_cost_usd"], 40.0)

    def test_cli_list_lint_and_json(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = app.main(["--list", "--json"])
        self.assertEqual(rc, 0)
        items = json.loads(buf.getvalue())
        self.assertEqual(len(items), 6)

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc2 = app.main(["--lint", "Write a blog post", "--json"])
        self.assertEqual(rc2, 0)
        lint_out = json.loads(buf2.getvalue())
        self.assertIn("score", lint_out)
        self.assertLess(lint_out["score"], 40)


if __name__ == "__main__":
    unittest.main()
