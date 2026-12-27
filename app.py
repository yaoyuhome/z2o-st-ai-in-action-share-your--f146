#!/usr/bin/env python3
"""AI Workflow OS — Quantitative AI Workflow, Stack ROI & Prompt Craft Engine.

Zero-dependency Python 3 toolkit built for the Superteam Ukraine "AI in Action"
bounty. Helps builders, creators, and operators design connected AI workflows,
quantify time/cost ROI with tool-cost deduplication, lint prompt quality, and
export replicable playbooks.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple


@dataclass(frozen=True)
class ToolSpec:
    """Represents a concrete tool used in an AI workflow."""

    name: str
    role: str
    monthly_cost_usd: float
    url: str


@dataclass(frozen=True)
class WorkflowStep:
    """A single stage in a connected AI pipeline."""

    stage: str
    tool: str
    input_artifact: str
    output_artifact: str
    human_checkpoint: str


@dataclass(frozen=True)
class WorkflowTemplate:
    """A battle-tested, replicable AI workflow across a core productivity domain."""

    id: str
    title: str
    category: str
    summary: str
    baseline_hours_per_week: float
    ai_hours_per_week: float
    quality_lift_pct: float
    tools: Tuple[ToolSpec, ...]
    steps: Tuple[WorkflowStep, ...]
    prompt_template: str
    pitfalls: Tuple[str, ...]
    replication_checklist: Tuple[str, ...]


@dataclass(frozen=True)
class WorkflowROI:
    """Quantitative ROI metrics for a single workflow."""

    workflow_id: str
    title: str
    category: str
    weekly_hours_saved: float
    annual_hours_saved: float
    time_reduction_pct: float
    monthly_tool_cost_usd: float
    monthly_time_value_usd: float
    net_monthly_value_usd: float
    roi_pct: float
    payback_days: float
    quality_lift_pct: float


@dataclass(frozen=True)
class StackSimulation:
    """Aggregated ROI and deduplicated tool stack for multiple workflows."""

    workflow_ids: Tuple[str, ...]
    hourly_rate_usd: float
    team_size: int
    total_baseline_hours_week: float
    total_ai_hours_week: float
    weekly_hours_saved: float
    annual_hours_saved: float
    time_reduction_pct: float
    deduplicated_tools: Tuple[ToolSpec, ...]
    gross_monthly_tool_cost_usd: float
    deduplicated_monthly_tool_cost_usd: float
    monthly_subscription_savings_usd: float
    monthly_time_value_usd: float
    net_monthly_value_usd: float
    annual_net_value_usd: float
    roi_pct: float
    avg_quality_lift_pct: float
    per_workflow: Tuple[WorkflowROI, ...]


@dataclass(frozen=True)
class PromptCriterionResult:
    """Evaluation result for a single prompt-engineering dimension."""

    name: str
    passed: bool
    score: int
    max_score: int
    feedback: str


@dataclass(frozen=True)
class PromptEvaluation:
    """Complete quality audit of a prompt."""

    score: int
    grade: str
    word_count: int
    criteria: Tuple[PromptCriterionResult, ...]
    suggestions: Tuple[str, ...]


# Canonical tool catalog (shared across workflows so stack pricing deduplicates cleanly)
TOOL_CATALOG: Dict[str, ToolSpec] = {
    "claude": ToolSpec(
        name="Claude Pro / Code",
        role="Long-context synthesis, architecture & coding",
        monthly_cost_usd=20.0,
        url="https://claude.ai",
    ),
    "gemini": ToolSpec(
        name="Gemini / AI Studio",
        role="Multimodal analysis, large-context docs & video",
        monthly_cost_usd=20.0,
        url="https://aistudio.google.com",
    ),
    "perplexity": ToolSpec(
        name="Perplexity",
        role="Citation-backed web & ecosystem research",
        monthly_cost_usd=20.0,
        url="https://www.perplexity.ai",
    ),
    "obsidian": ToolSpec(
        name="Obsidian (Local Markdown)",
        role="Local-first knowledge graph & prompt vault",
        monthly_cost_usd=0.0,
        url="https://obsidian.md",
    ),
    "git_cli": ToolSpec(
        name="Git + Python/Shell CLI",
        role="Deterministic verification, tests & automation",
        monthly_cost_usd=0.0,
        url="https://git-scm.com",
    ),
    "figma_canva": ToolSpec(
        name="Excalidraw / SVG Diagrams",
        role="Architecture visuals & social carousel cards",
        monthly_cost_usd=0.0,
        url="https://excalidraw.com",
    ),
}


WORKFLOW_LIBRARY: Tuple[WorkflowTemplate, ...] = (
    WorkflowTemplate(
        id="content_repurpose_engine",
        title="Research-to-Multi-Format Content Engine",
        category="AI for Content Creation",
        summary=(
            "Turn one deep technical note or Solana ecosystem teardown into an X thread, "
            "long-form article, and visual diagram script while preserving your authentic voice."
        ),
        baseline_hours_per_week=8.0,
        ai_hours_per_week=2.2,
        quality_lift_pct=35.0,
        tools=(TOOL_CATALOG["perplexity"], TOOL_CATALOG["claude"], TOOL_CATALOG["figma_canva"]),
        steps=(
            WorkflowStep(
                stage="1. Evidence Gathering",
                tool="Perplexity",
                input_artifact="Topic + 3 primary links",
                output_artifact="Cited fact sheet (Markdown)",
                human_checkpoint="Verify every stat and on-chain link against primary sources.",
            ),
            WorkflowStep(
                stage="2. Voice-Matched Drafting",
                tool="Claude Pro / Code",
                input_artifact="Fact sheet + 2 past writing samples",
                output_artifact="X thread (7 posts) + 900-word article",
                human_checkpoint="Cut generic openers; inject one personal lesson or screenshot.",
            ),
            WorkflowStep(
                stage="3. Visual Packaging",
                tool="Excalidraw / SVG Diagrams",
                input_artifact="Core mental model bullets",
                output_artifact="1 architecture visual + hero thumbnail",
                human_checkpoint="Confirm readability on mobile screen width.",
            ),
        ),
        prompt_template=(
            "<role>You are my technical editor for {audience}.</role>\n"
            "<context>Topic: {topic}. Source facts:\n{facts}\n"
            "Voice sample:\n{voice_sample}</context>\n"
            "<constraints>\n"
            "- No hype adjectives (revolutionary, game-changing, unlock).\n"
            "- Every claim must map to a fact in <context>.\n"
            "- Max 260 characters per X post.\n"
            "</constraints>\n"
            "<output_format>Return JSON with keys: hook, thread_posts[], key_takeaway, diagram_prompt.</output_format>\n"
            "<verification>Before finalizing, list any unsupported claims and remove them.</verification>"
        ),
        pitfalls=(
            "Publishing raw first-draft AI prose without injecting personal screenshots or data.",
            "Omitting negative constraints, which causes repetitive corporate buzzwords.",
            "Skipping source verification on protocol metrics or token numbers.",
        ),
        replication_checklist=(
            "Save 2-3 of your best past posts in a local `voice_samples.md` file.",
            "Always run a citation pass before drafting.",
            "Use a strict JSON or numbered template so you edit structure, not fluff.",
        ),
    ),
    WorkflowTemplate(
        id="solana_ship_sprint",
        title="Spec-First Test-Driven Project Ship Loop",
        category="AI for Project Building",
        summary=(
            "Ship working prototypes, CLI tools, and bounty deliverables in 1/3 the time using "
            "spec-first prompting, deterministic unit tests, and automated edge-case red-teaming."
        ),
        baseline_hours_per_week=15.0,
        ai_hours_per_week=5.0,
        quality_lift_pct=42.0,
        tools=(TOOL_CATALOG["claude"], TOOL_CATALOG["git_cli"]),
        steps=(
            WorkflowStep(
                stage="1. One-Page Spec",
                tool="Claude Pro / Code",
                input_artifact="Problem statement + user constraints",
                output_artifact="Data model, CLI contract & edge-case table",
                human_checkpoint="Approve interfaces before a single line of code is written.",
            ),
            WorkflowStep(
                stage="2. Test-First Implementation",
                tool="Git + Python/Shell CLI",
                input_artifact="Approved spec",
                output_artifact="Working module + passing unit test suite",
                human_checkpoint="Run tests locally and inspect failure paths.",
            ),
            WorkflowStep(
                stage="3. Red-Team & Docs",
                tool="Claude Pro / Code",
                input_artifact="Git diff + test output",
                output_artifact="Security/edge-case fixes + README quickstart",
                human_checkpoint="Verify commands in README execute cleanly from scratch.",
            ),
        ),
        prompt_template=(
            "<role>You are a senior systems engineer building {project_name}.</role>\n"
            "<context>Target stack: {stack}. Core requirements:\n{requirements}</context>\n"
            "<constraints>\n"
            "- Zero unnecessary external dependencies.\n"
            "- Write unit tests covering happy paths and boundary errors.\n"
            "- Do not mock away core business logic.\n"
            "</constraints>\n"
            "<output_format>Provide: 1) Architecture table, 2) Implementation code, 3) Unit tests, 4) Run command.</output_format>\n"
            "<verification>Trace 3 adversarial inputs (empty, negative, malformed) and confirm safe handling.</verification>"
        ),
        pitfalls=(
            "Prompting 'build the whole app' without locking down data structures first.",
            "Accepting AI-generated code without running automated unit tests.",
            "Letting context drift across 40+ chat turns instead of resetting with a clean spec.",
        ),
        replication_checklist=(
            "Create a 20-line `SPEC.md` before opening your coding agent.",
            "Require a single command (e.g. `python3 -m unittest`) that proves correctness.",
            "Commit small verified slices to Git after every green test run.",
        ),
    ),
    WorkflowTemplate(
        id="deliberate_skill_accelerator",
        title="Socratic Feynman Tutor & Decision Pre-Mortem",
        category="AI for Personal Growth",
        summary=(
            "Turn AI from an answer-crutch into an active-recall coach that exposes gaps in your "
            "understanding and stress-tests career or startup decisions before you commit."
        ),
        baseline_hours_per_week=6.0,
        ai_hours_per_week=2.5,
        quality_lift_pct=48.0,
        tools=(TOOL_CATALOG["gemini"], TOOL_CATALOG["obsidian"]),
        steps=(
            WorkflowStep(
                stage="1. Active Recall Interrogation",
                tool="Gemini / AI Studio",
                input_artifact="Concept or paper PDF + your 5-line explanation",
                output_artifact="Targeted Socratic questions exposing blind spots",
                human_checkpoint="Answer in your own words without copy-pasting.",
            ),
            WorkflowStep(
                stage="2. Decision Pre-Mortem",
                tool="Gemini / AI Studio",
                input_artifact="Decision memo + constraints",
                output_artifact="Top 5 failure modes + reversible experiment plan",
                human_checkpoint="Assign concrete kill-criteria and dates.",
            ),
            WorkflowStep(
                stage="3. Evergreen Note Capture",
                tool="Obsidian (Local Markdown)",
                input_artifact="Distilled mental models",
                output_artifact="Atomic Markdown note with 3 spaced-recall prompts",
                human_checkpoint="Review weekly during Sunday planning.",
            ),
        ),
        prompt_template=(
            "<role>You are a strict Socratic mentor in {domain}.</role>\n"
            "<context>Here is my current understanding of {concept}:\n{my_explanation}</context>\n"
            "<constraints>\n"
            "- Do NOT give me the full textbook answer immediately.\n"
            "- Ask one sharp question at a time to probe weak assumptions.\n"
            "- After 3 exchanges, summarize my blind spots and give 1 concrete drill.\n"
            "</constraints>\n"
            "<output_format>1) Diagnosis (2 sentences), 2) Next Socratic question, 3) Hint if stuck.</output_format>\n"
            "<verification>Confirm your question tests causal reasoning, not trivia.</verification>"
        ),
        pitfalls=(
            "Using AI to summarize books passively, which creates an illusion of competence.",
            "Asking sycophantic prompts ('Is my startup idea good?') instead of pre-mortem prompts.",
            "Leaving insights trapped in chat history instead of saving atomic notes.",
        ),
        replication_checklist=(
            "Never ask 'explain X' before writing your own 3-sentence attempt first.",
            "Run a 5-minute pre-mortem prompt before any >$500 or >2-week commitment.",
            "Store reusable lessons in a plain-text Markdown folder you own forever.",
        ),
    ),
    WorkflowTemplate(
        id="local_first_agent_hub",
        title="Connected Local-First AI Hub (Vault + CLI + Prompts)",
        category="AI Tools & Setups",
        summary=(
            "Connect your Markdown knowledge vault, Git-versioned prompt templates, and CLI scripts "
            "so every AI session starts with rich local context instead of repetitive copy-pasting."
        ),
        baseline_hours_per_week=5.0,
        ai_hours_per_week=1.4,
        quality_lift_pct=38.0,
        tools=(TOOL_CATALOG["obsidian"], TOOL_CATALOG["git_cli"], TOOL_CATALOG["claude"]),
        steps=(
            WorkflowStep(
                stage="1. Context Pack Assembly",
                tool="Obsidian (Local Markdown)",
                input_artifact="Project notes + style guide + glossary",
                output_artifact="Single clean context bundle (<4k tokens)",
                human_checkpoint="Prune stale notes so signal-to-noise stays high.",
            ),
            WorkflowStep(
                stage="2. Parameterized Prompt Run",
                tool="Git + Python/Shell CLI",
                input_artifact="Versioned prompt template + variables",
                output_artifact="Rendered, auditable prompt payload",
                human_checkpoint="Version-control prompt improvements like production code.",
            ),
            WorkflowStep(
                stage="3. Structured Output Ingestion",
                tool="Claude Pro / Code",
                input_artifact="Context bundle + prompt payload",
                output_artifact="Validated JSON/Markdown saved back to vault",
                human_checkpoint="Diff output against previous run.",
            ),
        ),
        prompt_template=(
            "<role>You are an operations integrator working inside my local workspace.</role>\n"
            "<context>Workspace manifest:\n{manifest}\nCurrent goal: {goal}</context>\n"
            "<constraints>\n"
            "- Output strictly valid Markdown or JSON with deterministic headings.\n"
            "- Reference only files listed in <context>.\n"
            "</constraints>\n"
            "<output_format>Structured Markdown with sections: Summary, Actions, Updated Artifacts.</output_format>\n"
            "<verification>Check that every file path referenced exists in the manifest.</verification>"
        ),
        pitfalls=(
            "Paying for 6 overlapping AI SaaS wrappers when 2 core models + local Markdown suffice.",
            "Dumping 50,000 tokens of uncurated notes into every prompt ('context rot').",
            "Not versioning prompts, making it impossible to know why output quality regressed.",
        ),
        replication_checklist=(
            "Keep a `/prompts` folder in Git with one file per recurring workflow.",
            "Maintain a 1-page `CONTEXT.md` per active project.",
            "Audit AI subscriptions quarterly and cancel single-use wrappers.",
        ),
    ),
    WorkflowTemplate(
        id="context_engineering_guardrails",
        title="Context Engineering & Verification Guardrail Protocol",
        category="AI Strategies & Tips",
        summary=(
            "Eliminate 80% of hallucinations and generic outputs using XML-delimited context, "
            "negative constraints, few-shot anchors, and mandatory self-critique passes."
        ),
        baseline_hours_per_week=4.5,
        ai_hours_per_week=1.5,
        quality_lift_pct=55.0,
        tools=(TOOL_CATALOG["claude"], TOOL_CATALOG["gemini"]),
        steps=(
            WorkflowStep(
                stage="1. Contract Framing",
                tool="Claude Pro / Code",
                input_artifact="Raw task idea",
                output_artifact="XML-structured prompt with explicit schema & bans",
                human_checkpoint="Check that success criteria are objectively verifiable.",
            ),
            WorkflowStep(
                stage="2. Two-Pass Generation",
                tool="Gemini / AI Studio",
                input_artifact="Draft output + rubric",
                output_artifact="Adversarial critique + refined final version",
                human_checkpoint="Compare pass 1 vs pass 2 diff to confirm real improvement.",
            ),
        ),
        prompt_template=(
            "<role>You are an adversarial reviewer auditing {artifact_type}.</role>\n"
            "<context>Draft to audit:\n{draft}\nEvaluation rubric:\n{rubric}</context>\n"
            "<constraints>\n"
            "- Quote exact failing lines before suggesting fixes.\n"
            "- Prioritize factual errors and missing edge cases over cosmetic wording.\n"
            "</constraints>\n"
            "<output_format>Markdown table: Issue | Severity (P0-P2) | Exact Fix.</output_format>\n"
            "<verification>Verify every P0 issue has a concrete, copy-pasteable fix.</verification>"
        ),
        pitfalls=(
            "Treating prompting as magic incantations instead of clear input/output contracts.",
            "Asking the same model in the same turn 'are you sure?' without a concrete rubric.",
            "Mixing brainstorming and strict formatting in a single overloaded step.",
        ),
        replication_checklist=(
            "Separate divergent brainstorming from convergent editing into 2 distinct prompts.",
            "Include at least 1 concrete good example and 2 explicit 'do not' rules.",
            "Use XML tags (`<context>`, `<constraints>`, `<output_format>`) to prevent instruction bleed.",
        ),
    ),
    WorkflowTemplate(
        id="autonomous_micro_agents",
        title="Parallel Specialist Micro-Agents & Research Scout",
        category="What's Next",
        summary=(
            "Preview the next wave of personal leverage: lightweight parallel specialist agents "
            "(Researcher, Builder, Red-Teamer) coordinated through deterministic local artifacts."
        ),
        baseline_hours_per_week=7.0,
        ai_hours_per_week=1.8,
        quality_lift_pct=45.0,
        tools=(TOOL_CATALOG["gemini"], TOOL_CATALOG["perplexity"], TOOL_CATALOG["git_cli"]),
        steps=(
            WorkflowStep(
                stage="1. Parallel Discovery Fan-Out",
                tool="Perplexity",
                input_artifact="3 independent research questions",
                output_artifact="3 structured JSON briefs saved to disk",
                human_checkpoint="Review source diversity and recency.",
            ),
            WorkflowStep(
                stage="2. Synthesis & Spec Generation",
                tool="Gemini / AI Studio",
                input_artifact="Combined JSON briefs",
                output_artifact="Ranked opportunity matrix + action plan",
                human_checkpoint="Select top 1 bet to execute this week.",
            ),
            WorkflowStep(
                stage="3. Automated Verification Gate",
                tool="Git + Python/Shell CLI",
                input_artifact="Generated artifacts",
                output_artifact="Schema + unit-test pass badge",
                human_checkpoint="Approve final PR or publication.",
            ),
        ),
        prompt_template=(
            "<role>You are a specialist scout agent investigating {domain}.</role>\n"
            "<context>Research scope: {scope}. Time horizon: {horizon}.</context>\n"
            "<constraints>\n"
            "- Separate verified facts from hypotheses.\n"
            "- Include primary source URLs and confidence levels (High/Med/Low).\n"
            "</constraints>\n"
            "<output_format>JSON object with keys: findings[], contradictions[], next_experiments[].</output_format>\n"
            "<verification>Flag any finding with fewer than 2 independent sources as Low confidence.</verification>"
        ),
        pitfalls=(
            "Giving autonomous agents write/spend permissions without deterministic verification gates.",
            "Over-engineering 10-agent graphs when a 3-step linear script is faster and cheaper.",
            "Ignoring token cost observability on recurring scheduled loops.",
        ),
        replication_checklist=(
            "Start with human-in-the-loop checkpoints before automating end-to-end.",
            "Pass structured JSON files between stages so every step is inspectable and replayable.",
            "Log runtime, token budget, and pass/fail status for every run.",
        ),
    ),
)


WORKFLOW_INDEX: Dict[str, WorkflowTemplate] = {wf.id: wf for wf in WORKFLOW_LIBRARY}


def get_workflow(workflow_id: str) -> WorkflowTemplate:
    """Return a workflow template by ID or raise ValueError."""
    if workflow_id not in WORKFLOW_INDEX:
        available = ", ".join(WORKFLOW_INDEX.keys())
        raise ValueError(f"Unknown workflow '{workflow_id}'. Available: {available}")
    return WORKFLOW_INDEX[workflow_id]


def calculate_workflow_roi(
    workflow: WorkflowTemplate,
    hourly_rate_usd: float = 50.0,
) -> WorkflowROI:
    """Calculate quantitative time and financial ROI for a single workflow."""
    if hourly_rate_usd < 0:
        raise ValueError("hourly_rate_usd must be non-negative")
    if workflow.baseline_hours_per_week <= 0:
        raise ValueError("baseline_hours_per_week must be positive")

    weekly_saved = max(0.0, workflow.baseline_hours_per_week - workflow.ai_hours_per_week)
    annual_saved = round(weekly_saved * 52.0, 2)
    time_reduction_pct = round((weekly_saved / workflow.baseline_hours_per_week) * 100.0, 1)

    # Deduplicate tools within the workflow itself just in case
    unique_tools = {tool.name: tool for tool in workflow.tools}
    monthly_cost = round(sum(t.monthly_cost_usd for t in unique_tools.values()), 2)

    monthly_hours_saved = weekly_saved * (52.0 / 12.0)
    monthly_value = round(monthly_hours_saved * hourly_rate_usd, 2)
    net_monthly = round(monthly_value - monthly_cost, 2)

    if monthly_cost == 0.0:
        roi_pct = 9999.0 if monthly_value > 0 else 0.0
        payback_days = 0.0
    else:
        roi_pct = round((net_monthly / monthly_cost) * 100.0, 1)
        daily_value = monthly_value / 30.0
        payback_days = round(monthly_cost / daily_value, 1) if daily_value > 0 else 999.0

    return WorkflowROI(
        workflow_id=workflow.id,
        title=workflow.title,
        category=workflow.category,
        weekly_hours_saved=round(weekly_saved, 2),
        annual_hours_saved=annual_saved,
        time_reduction_pct=time_reduction_pct,
        monthly_tool_cost_usd=monthly_cost,
        monthly_time_value_usd=monthly_value,
        net_monthly_value_usd=net_monthly,
        roi_pct=roi_pct,
        payback_days=payback_days,
        quality_lift_pct=workflow.quality_lift_pct,
    )


def simulate_weekly_stack(
    workflow_ids: Sequence[str],
    hourly_rate_usd: float = 50.0,
    team_size: int = 1,
) -> StackSimulation:
    """Compose multiple workflows and compute deduplicated stack cost & ROI."""
    if not workflow_ids:
        raise ValueError("workflow_ids must contain at least one workflow ID")
    if hourly_rate_usd < 0:
        raise ValueError("hourly_rate_usd must be non-negative")
    if team_size < 1:
        raise ValueError("team_size must be at least 1")

    # Preserve order while deduplicating IDs
    seen_ids: List[str] = []
    for wid in workflow_ids:
        if wid not in seen_ids:
            seen_ids.append(wid)

    workflows = [get_workflow(wid) for wid in seen_ids]
    per_workflow = tuple(calculate_workflow_roi(wf, hourly_rate_usd) for wf in workflows)

    baseline_week = round(sum(wf.baseline_hours_per_week for wf in workflows) * team_size, 2)
    ai_week = round(sum(wf.ai_hours_per_week for wf in workflows) * team_size, 2)
    saved_week = round(max(0.0, baseline_week - ai_week), 2)
    saved_year = round(saved_week * 52.0, 2)
    reduction_pct = round((saved_week / baseline_week) * 100.0, 1) if baseline_week > 0 else 0.0

    gross_monthly_cost = round(sum(item.monthly_tool_cost_usd for item in per_workflow) * team_size, 2)
    dedup_tool_map: Dict[str, ToolSpec] = {}
    for wf in workflows:
        for tool in wf.tools:
            dedup_tool_map[tool.name] = tool
    dedup_tools = tuple(dedup_tool_map.values())
    dedup_monthly_cost = round(sum(t.monthly_cost_usd for t in dedup_tools) * team_size, 2)
    subscription_savings = round(max(0.0, gross_monthly_cost - dedup_monthly_cost), 2)

    monthly_value = round(saved_week * (52.0 / 12.0) * hourly_rate_usd, 2)
    net_monthly = round(monthly_value - dedup_monthly_cost, 2)
    annual_net = round(net_monthly * 12.0, 2)

    if dedup_monthly_cost == 0.0:
        roi_pct = 9999.0 if monthly_value > 0 else 0.0
    else:
        roi_pct = round((net_monthly / dedup_monthly_cost) * 100.0, 1)

    avg_quality = round(sum(wf.quality_lift_pct for wf in workflows) / len(workflows), 1)

    return StackSimulation(
        workflow_ids=tuple(seen_ids),
        hourly_rate_usd=hourly_rate_usd,
        team_size=team_size,
        total_baseline_hours_week=baseline_week,
        total_ai_hours_week=ai_week,
        weekly_hours_saved=saved_week,
        annual_hours_saved=saved_year,
        time_reduction_pct=reduction_pct,
        deduplicated_tools=dedup_tools,
        gross_monthly_tool_cost_usd=gross_monthly_cost,
        deduplicated_monthly_tool_cost_usd=dedup_monthly_cost,
        monthly_subscription_savings_usd=subscription_savings,
        monthly_time_value_usd=monthly_value,
        net_monthly_value_usd=net_monthly,
        annual_net_value_usd=annual_net,
        roi_pct=roi_pct,
        avg_quality_lift_pct=avg_quality,
        per_workflow=per_workflow,
    )


def render_prompt(workflow_id: str, variables: Dict[str, str]) -> str:
    """Render a workflow's parameterized prompt template and validate placeholders."""
    wf = get_workflow(workflow_id)
    placeholders = sorted(set(re.findall(r"\{([a-zA-Z0-9_]+)\}", wf.prompt_template)))
    missing = [key for key in placeholders if key not in variables or not str(variables[key]).strip()]
    if missing:
        raise ValueError(f"Missing required template variables: {', '.join(missing)}")
    return wf.prompt_template.format(**variables)


def evaluate_prompt_craft(prompt: str) -> PromptEvaluation:
    """Score a prompt (0-100) across 6 practical prompt-engineering dimensions."""
    cleaned = prompt.strip()
    if not cleaned:
        raise ValueError("prompt must not be empty")

    lower = cleaned.lower()
    words = re.findall(r"\b\w+\b", cleaned)
    word_count = len(words)

    checks: List[Tuple[str, bool, int, str, str]] = [
        (
            "Role / Persona",
            bool(re.search(r"(<role>|you are\b|act as\b|as a\b|mentor|editor|engineer|reviewer)", lower)),
            15,
            "Defines a clear specialist perspective.",
            "Add a specific role (e.g., 'You are a senior Solana protocol auditor').",
        ),
        (
            "Context & Audience",
            bool(re.search(r"(<context>|context:|background:|audience|goal:|requirements|source)", lower))
            or word_count >= 35,
            20,
            "Supplies concrete context for grounded output.",
            "Include target audience, source facts, or workspace context to prevent generic filler.",
        ),
        (
            "Explicit Constraints / Bans",
            bool(re.search(r"(<constraints>|do not\b|don't\b|never\b|avoid\b|must\b|max\b|limit\b|no hype)", lower)),
            20,
            "Sets clear guardrails and negative constraints.",
            "Add 2-3 negative constraints (e.g., max length, banned buzzwords, zero-hallucination rule).",
        ),
        (
            "Output Schema / Format",
            bool(re.search(r"(<output_format>|json|markdown|table|bullet|numbered|keys:|sections:)", lower)),
            20,
            "Specifies an actionable, structured output format.",
            "Specify an exact output format (JSON keys, Markdown table, or numbered sections).",
        ),
        (
            "Verification / Self-Critique",
            bool(re.search(r"(<verification>|verify|check\b|audit|critique|before finalizing|edge case|flag any)", lower)),
            15,
            "Includes a verification step to catch errors before output.",
            "Add a verification step ('Before finalizing, flag unsupported claims or edge cases').",
        ),
        (
            "Structural Delimiters",
            bool(re.search(r"(<[a-z_]+>|```|###|\n-\s|\n\d+\.)", cleaned)),
            10,
            "Uses clean delimiters to separate instructions from data.",
            "Separate instructions, context, and constraints using XML tags or Markdown headers.",
        ),
    ]

    criteria: List[PromptCriterionResult] = []
    suggestions: List[str] = []
    total_score = 0

    for name, passed, max_pts, pass_msg, fail_msg in checks:
        pts = max_pts if passed else 0
        total_score += pts
        criteria.append(
            PromptCriterionResult(
                name=name,
                passed=passed,
                score=pts,
                max_score=max_pts,
                feedback=pass_msg if passed else fail_msg,
            )
        )
        if not passed:
            suggestions.append(fail_msg)

    if total_score >= 90:
        grade = "A+"
    elif total_score >= 80:
        grade = "A"
    elif total_score >= 65:
        grade = "B"
    elif total_score >= 45:
        grade = "C"
    else:
        grade = "D"

    return PromptEvaluation(
        score=total_score,
        grade=grade,
        word_count=word_count,
        criteria=tuple(criteria),
        suggestions=tuple(suggestions),
    )


def export_stack_playbook_md(sim: StackSimulation) -> str:
    """Generate a ready-to-use Markdown playbook from a simulated workflow stack."""
    lines = [
        "# Personal AI Workflow Playbook",
        "",
        "## Quantitative Impact Summary",
        f"- **Selected Workflows:** {len(sim.workflow_ids)}",
        f"- **Team Size:** {sim.team_size}",
        f"- **Hourly Rate Benchmark:** ${sim.hourly_rate_usd:.2f}/hr",
        f"- **Weekly Time Saved:** {sim.weekly_hours_saved:.1f} hrs/week ({sim.time_reduction_pct:.1f}% reduction)",
        f"- **Annual Time Reclaimed:** {sim.annual_hours_saved:.1f} hrs/year",
        f"- **Deduplicated Monthly Tool Cost:** ${sim.deduplicated_monthly_tool_cost_usd:.2f}/mo "
        f"(saved ${sim.monthly_subscription_savings_usd:.2f}/mo via shared subscriptions)",
        f"- **Net Annual Value:** ${sim.annual_net_value_usd:,.2f} (ROI: {sim.roi_pct:.1f}%)",
        "",
        "## Connected Tool Stack",
        "| Tool | Role | Monthly Cost | Link |",
        "| :--- | :--- | ---: | :--- |",
    ]
    for tool in sim.deduplicated_tools:
        lines.append(f"| {tool.name} | {tool.role} | ${tool.monthly_cost_usd:.2f} | {tool.url} |")

    lines.append("")
    lines.append("## Workflow Blueprints")
    for wid in sim.workflow_ids:
        wf = get_workflow(wid)
        lines.extend(
            [
                f"### {wf.title} ({wf.category})",
                wf.summary,
                "",
                "**Pipeline Stages:**",
            ]
        )
        for step in wf.steps:
            lines.append(
                f"- **{step.stage}** (`{step.tool}`): {step.input_artifact} -> {step.output_artifact} "
                f"*(Human check: {step.human_checkpoint})*"
            )
        lines.extend(
            [
                "",
                "**Mistakes to Avoid:**",
                *[f"- {pitfall}" for pitfall in wf.pitfalls],
                "",
            ]
        )
    return "\n".join(lines).strip() + "\n"


def export_report_json(sim: StackSimulation) -> str:
    """Serialize a StackSimulation to pretty JSON."""
    return json.dumps(asdict(sim), indent=2)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-workflow-os",
        description="AI Workflow OS — Quantify AI workflows, deduplicate tool stacks, and lint prompts.",
    )
    parser.add_argument("--list", action="store_true", help="List all built-in workflows.")
    parser.add_argument(
        "--stack",
        type=str,
        default=",".join(wf.id for wf in WORKFLOW_LIBRARY),
        help="Comma-separated workflow IDs to simulate (default: all 6 workflows).",
    )
    parser.add_argument("--hourly-rate", type=float, default=50.0, help="Hourly value in USD (default: 50).")
    parser.add_argument("--team-size", type=int, default=1, help="Number of people using the stack (default: 1).")
    parser.add_argument("--lint", type=str, default=None, help="Evaluate a prompt string and return quality score.")
    parser.add_argument("--export-md", action="store_true", help="Export the simulated stack as a Markdown playbook.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.list:
        if args.json:
            print(json.dumps([{"id": w.id, "title": w.title, "category": w.category} for w in WORKFLOW_LIBRARY], indent=2))
        else:
            for wf in WORKFLOW_LIBRARY:
                print(f"- {wf.id:30s} | {wf.category:25s} | {wf.title}")
        return 0

    if args.lint is not None:
        result = evaluate_prompt_craft(args.lint)
        if args.json:
            print(json.dumps(asdict(result), indent=2))
        else:
            print(f"Prompt Craft Score: {result.score}/100 (Grade {result.grade}, {result.word_count} words)")
            for c in result.criteria:
                mark = "PASS" if c.passed else "FAIL"
                print(f"  [{mark}] {c.name} ({c.score}/{c.max_score}): {c.feedback}")
        return 0

    ids = [part.strip() for part in args.stack.split(",") if part.strip()]
    sim = simulate_weekly_stack(ids, hourly_rate_usd=args.hourly_rate, team_size=args.team_size)

    if args.export_md:
        print(export_stack_playbook_md(sim))
    elif args.json:
        print(export_report_json(sim))
    else:
        print(f"AI Workflow OS Stack Simulation ({len(sim.workflow_ids)} workflows, team={sim.team_size})")
        print(f"  Weekly Hours Saved : {sim.weekly_hours_saved:.1f} hrs/wk ({sim.time_reduction_pct:.1f}% reduction)")
        print(f"  Annual Hours Saved : {sim.annual_hours_saved:.1f} hrs/yr")
        print(
            f"  Monthly Tool Cost  : ${sim.deduplicated_monthly_tool_cost_usd:.2f}/mo "
            f"(dedup saved ${sim.monthly_subscription_savings_usd:.2f}/mo)"
        )
        print(f"  Net Annual Value   : ${sim.annual_net_value_usd:,.2f} (ROI: {sim.roi_pct:.1f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
