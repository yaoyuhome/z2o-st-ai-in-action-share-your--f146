# AI in Action: Lessons From Running 160+ Real Autonomous Agent Missions

> Built for **Superteam Ukraine (`@SuperteamUA`)** — **[AI in Action: Share Your Workflows, Strategies & Setups](https://earn.superteam.fun/listing/ai-in-action-share-your-workflows-strategies-and-setups/)**
>
> **Interactive Visual Field Report & Live Workbench:** https://yaoyuhome.github.io/z2o-st-ai-in-action-share-your--f146/

---

## Why This Exists (No Generic AI Fluff)

Most "AI productivity" posts list 30 generic tools without testing how they actually fail under real-world pressure. Over the past week, we built a local-first macOS multi-agent orchestration engine with **$0 starting capital** and executed **161 logged autonomous missions** across 8 real workstreams.

This repository packages our **interactive visual field report (`index.html`)** and a **zero-dependency Python 3 CLI (`app.py` + `test_app.py`)** so any builder, researcher, or founder in the Solana & AI ecosystem can replicate the exact patterns that worked — and skip the costly traps we hit first.

---

## The 6-Stage Architecture That Actually Survived Production

```text
[1. Multi-CLI Pool] -> [2. 0-Token Pre-Gate] -> [3. Sandbox Maker]
                                                       |
[6. Scored Hitlist] <- [5. Dry-Well Breaker] <- [4. Risk Officer Gate]
```

1. **Multi-CLI Model Pool (`Claude Code CLI`, `Codex CLI`, `AGY CLI` + `DeepSeek` / `Gemini` / `OpenAI` APIs):**
   Layer local subscription CLIs ahead of metered APIs, lock one driver while stabilizing, and explicitly detect `RESOURCE_EXHAUSTED` quota errors so long loops sleep cleanly instead of falsely blacklisting uninspected work.
2. **0-Token Pre-Gate Shield (Biggest Leverage Multiplier):**
   Run deterministic Python REST checks + static regex pre-scans **before** spending a single LLM token. Across 161 missions, this eliminated **45+ wasted AI runs** (filtering >120-day zombie repos, 15–2,400 bot dogpiles, and non-eligible VDP assets at **$0 token cost**).
3. **Isolated Sandbox Maker:**
   Execute coding tasks inside ephemeral `./sandboxes/` directories with process-group `SIGKILL` timeouts and automatic terminal cleanup (keeping total disk footprint around ~30 MB after 160+ repo clones).
4. **Adversarial Risk Officer Gate:**
   Never let the generator grade its own output. Enforce real `unittest`/`pytest` runs, headless JavaScript validation, secret-leak checks, and automated upstream open-PR duplicate detection before shipping anything.
5. **Dry-Well Circuit Breaker:**
   Track real yield per channel in SQLite WAL. When a channel hits consecutive dry runs, automatically cool it down and shift compute horizontally instead of burning quota on a dead channel.
6. **Scored Hitlist (0–100) + Winning SOP Distillation:**
   Rank every candidate transparently (`Certainty /40 + Payout /25 + Readiness /20 + Leverage /15`) and freeze verified workflows into reusable JSON SOP blueprints.

---

## Brutally Honest Lessons Learned

- **Where Autonomous AI Failed:**
  - *Public zero-friction micro-bounties:* Open $30–$50 issues are immediately swarmed by 15 to 2,400+ AI bots.
  - *Silent quota failures:* Naive CLI wrappers treat quota errors as "no result found" and silently drop great targets.
  - *Zero-traffic free micro-tools:* Shipping polished utilities with voluntary tip links produces $0 without an existing distribution channel.
- **Where Autonomous AI Excelled:**
  - *Deterministic 0-token pre-filtering + deep scoped code review:* Narrowing focus via static sink pre-scans enabled our local pipeline to uncover genuine production authorization and OAuth2 state-binding flaws (handled strictly via private responsible disclosure) while automatically catching duplicate open upstream PRs.
  - *Test-gated rapid prototyping:* Pairing an isolated coding CLI with automated unit-test + browser verification shipped 24 verified, clean open-source deliverables with zero broken syntax.

---

## Quickstart (Zero Dependencies, Python 3.9+)

```bash
# 1. Run unit tests (100% pass)
python3 -m unittest discover -v

# 2. Simulate 0-token pre-gate compute & time savings
python3 app.py --roi --weekly-targets 100 --filter-pct 60

# 3. Score any AI project opportunity (Certainty/40, Payout/25, Readiness/20, Leverage/15)
python3 app.py --score 34 24 20 14

# 4. Lint your own prompt against the 6 production engineering guardrails
python3 app.py --lint "Write a thread about Solana."

# 5. Export the full 5-workflow Markdown playbook
python3 app.py --export-playbook
```

---

## Open-Source & Public Good

Released under the MIT License for the **Superteam Ukraine (`@SuperteamUA`)** community. Voluntary open-source proceeds pledged to [Open Source Collective](https://opencollective.com/opensource).
