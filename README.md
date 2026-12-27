# AI Workflow OS — Practical AI Workflows, Strategies & Connected Setups

Built for the **Superteam Ukraine** bounty: **[AI in Action: Share Your Workflows, Strategies & Setups](https://earn.superteam.fun/listing/ai-in-action-share-your-workflows-strategies-and-setups/)**.

**AI Workflow OS** is a practical, replicable open-source toolkit and interactive playbook showing how Solana builders, creators, and operators connect AI tools into high-leverage daily workflows—backed by a zero-dependency Python 3 ROI & Prompt Craft engine and an interactive dark-mode web dashboard.

---

## Architecture & What's Included

| File | Purpose |
| :--- | :--- |
| [`app.py`](app.py) | Zero-dependency Python 3 engine: 6 battle-tested workflows across all bounty scope areas, deduplicated tool-stack ROI simulator, prompt template renderer, 6-dimension Prompt Craft Linter, and Markdown/JSON playbook exporter. |
| [`test_app.py`](test_app.py) | Comprehensive `unittest` suite verifying workflow schemas, ROI math, subscription deduplication, team scaling, prompt linting, template rendering, and CLI outputs. |
| [`index.html`](index.html) | Self-contained dark-mode interactive web dashboard (GitHub Pages ready, zero external CDN dependencies) with live ROI simulator, visual workflow inspector, copyable prompt contracts, and real-time Prompt Craft Linter. |
| [`README.md`](README.md) | Complete documentation, connected tool stack, verification results, and ready-to-paste `SUBMISSION_KIT`. |

---

## The 6 Replicable Workflows (Covering Every Scope Area)

1. **AI for Content Creation — Research-to-Multi-Format Content Engine**
   - *Pipeline:* [Perplexity](https://www.perplexity.ai) (cited fact sheet) → [Claude](https://claude.ai) (voice-matched X thread + 900-word article) → [Excalidraw](https://excalidraw.com) (mobile-ready diagram).
   - *Impact:* `8.0 hrs/wk → 2.2 hrs/wk` (`72.5%` time reduction).
2. **AI for Project Building — Spec-First Test-Driven Project Ship Loop**
   - *Pipeline:* 1-page `SPEC.md` → Test-first implementation via [Claude](https://claude.ai) + [Git/CLI](https://git-scm.com) → Adversarial red-team diff review.
   - *Impact:* `15.0 hrs/wk → 5.0 hrs/wk` (`66.7%` time reduction).
3. **AI for Personal Growth — Socratic Feynman Tutor & Decision Pre-Mortem**
   - *Pipeline:* Active-recall interrogation & pre-mortem via [Gemini AI Studio](https://aistudio.google.com) → Evergreen atomic notes in [Obsidian](https://obsidian.md).
   - *Impact:* `6.0 hrs/wk → 2.5 hrs/wk` (`58.3%` time reduction).
4. **AI Tools & Setups — Connected Local-First AI Hub**
   - *Pipeline:* Curated `<4k`-token local Markdown context bundle → Git-versioned prompt templates → Validated JSON/Markdown written back to vault.
   - *Impact:* `5.0 hrs/wk → 1.4 hrs/wk` (`72.0%` time reduction).
5. **AI Strategies & Tips — Context Engineering & Verification Guardrail Protocol**
   - *Pipeline:* XML-delimited contract framing (`<role>`, `<context>`, `<constraints>`, `<output_format>`, `<verification>`) → Two-pass adversarial rubric audit.
   - *Impact:* `4.5 hrs/wk → 1.5 hrs/wk` (`66.7%` time reduction).
6. **What's Next — Parallel Specialist Micro-Agents & Research Scout**
   - *Pipeline:* Parallel discovery fan-out → Synthesis & opportunity matrix → Deterministic schema/unit-test verification gate before human approval.
   - *Impact:* `7.0 hrs/wk → 1.8 hrs/wk` (`74.3%` time reduction).

---

## Quickstart & CLI Usage

Requires only **Python 3.9+** (standard library only, zero `pip install` needed):

```bash
# 1. List all 6 workflows
python3 app.py --list

# 2. Simulate full stack ROI at $60/hr for a 2-person team
python3 app.py --hourly-rate 60 --team-size 2

# 3. Export a complete Markdown playbook for selected workflows
python3 app.py --stack content_repurpose_engine,solana_ship_sprint --export-md

# 4. Lint any prompt against the 6 engineering guardrails
python3 app.py --lint "Write a thread about Solana."
```

### Live Interactive Web Demo
Open `index.html` directly in any browser (or serve via GitHub Pages) to:
- Toggle workflows and see deduplicated subscription costs and annual leverage update in real time.
- Inspect each workflow's pipeline stages, human checkpoints, pitfalls, and one-click copyable prompt templates.
- Paste your own prompts into the **Live Prompt Craft Linter** for instant 0–100 scoring and actionable fixes.

---

## Verification Results

Run the automated test suite locally:

```bash
python3 -m unittest discover -q
```

All unit tests validate:
- All 6 bounty scope areas are represented with valid HTTPS tool links and `>=90/100` built-in prompt contracts.
- Exact ROI math and shared subscription cost deduplication (preventing double-counting tools used across multiple workflows).
- Prompt Craft Linter accuracy between weak generic prompts (`Grade D`) and structured contracts (`Grade A+`).
- Template variable rendering, Markdown/JSON export integrity, and CLI execution.

---

## SUBMISSION_KIT

> Ready-to-paste submission text for Superteam Earn (`AI in Action: Share Your Workflows, Strategies & Setups`):

**Title:** AI Workflow OS: 6 Replicable AI Workflows, Connected Tool Economics & Live Prompt Linter (Open-Source Toolkit + Interactive Playbook)

**Tag:** `@SuperteamUA` / Superteam Ukraine

**Summary:**
Most "AI productivity" posts list 50 random tools without showing how anything actually connects—or whether the stack is worth the subscription cost. **AI Workflow OS** is a practical, open-source playbook and interactive workbench built to help Solana builders, creators, and entrepreneurs replicate real-world AI workflows immediately.

**What's Inside:**
1. **6 End-to-End Workflows Covering Every Area:**
   - *Content Creation:* Research-to-Multi-Format Content Engine (Perplexity → Claude → Excalidraw) with voice-matching and zero-hype constraints.
   - *Project Building:* Spec-First, Test-Driven Ship Loop (1-page spec → unit tests → adversarial red-team pass).
   - *Personal Growth:* Socratic Feynman Tutor & Decision Pre-Mortem (turning AI from a passive summary crutch into an active-recall coach).
   - *Tools & Setups:* Connected Local-First AI Hub (Obsidian Markdown vault + Git-versioned prompts + CLI scripts).
   - *Strategies & Tips:* Context Engineering & Verification Protocol (XML delimiters, negative constraints, and two-pass rubric audits).
   - *What's Next:* Parallel Specialist Micro-Agents coordinated through deterministic local JSON artifacts and verification gates.
2. **Interactive Web Dashboard (`index.html`):** Toggle workflows, adjust your hourly rate and team size, inspect human-in-the-loop checkpoints, copy production prompt contracts in one click, and score your own prompts in the **Live Prompt Craft Linter**.
3. **Zero-Dependency Python 3 Engine (`app.py` + `test_app.py`):** Run locally to calculate deduplicated subscription ROI, lint prompts from the terminal, and export custom Markdown playbooks.

**Core Lessons Learned (Mistakes to Avoid):**
- Don't pay for 6 overlapping wrappers—2 frontier models + local Markdown + Git-versioned prompts beat bloated stacks.
- Always separate divergent brainstorming from convergent editing, and pair every generative step with a human checkpoint or automated unit test.
- Treat prompts as versioned input/output contracts (`<role>`, `<context>`, `<constraints>`, `<output_format>`, `<verification>`), not one-off chat messages.

**Open-Source & Charity-Direct Support:**
This submission is released as an open-source public good with charity-direct support for **Open Source Collective (501(c)(6) Open-Source Non-Profit)** (https://opencollective.com/opensource).
