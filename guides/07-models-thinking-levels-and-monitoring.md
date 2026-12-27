# 07 — Models, Thinking Levels & Monitoring New Releases

**Official sources:** [Choose a model](https://antigravity.google/docs/models/) · [Business & Enterprise models](https://antigravity.google/docs/business/models/) · [Thinking effort (`/effort`)](https://antigravity.google/docs/cli/commands/effort/) · [Permissions Reference](https://antigravity.google/docs/permissions/)  
**Core goal:** Pick the right model and thinking level for every job, understand Personal vs. Google Workspace model access, scope safe "Always Allow" rules, and build a weekly automation that watches for newly released models.

---

## 1. All Antigravity Models at a Glance

You can switch models at any time from the model selector under the chat box (or `/model` in the CLI). Each model is tuned for a different balance of speed, reasoning depth, and token efficiency:

| Model | What It Excels At | Thinking Levels | Default | Plan Availability |
| --- | --- | --- | --- | --- |
| **Gemini Neon** (`gemini-4-neon`) | **Balanced frontier flagship.** Best all-around reasoning, tricky judgment calls, complex tool workflows, 512K-context synthesis, and planning. Default model on paid plans & default **Orchestrator Planner**. | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `High` | Paid AI Pro†, AI Ultra, Team, Workspace PAYG, Enterprise |
| **Gemini Carbon** (`gemini-4-carbon`) | **Deepest single-model reasoning.** Built for long-horizon software engineering, designing complex systems from scratch, subtle concurrency/race-condition debugging, scientific analysis, and security audits. | `Low`, `Medium`, `High` | `Medium` | Paid AI Pro†, AI Ultra, Team, Workspace PAYG, Enterprise |
| **Gemini Helium** (`gemini-helium`) | **Fast everyday workhorse.** Built for focused execution, high-frequency coding, tool-heavy loops (Gmail/Calendar/API scans), and parallel subagents—with a 512K context window and much higher token efficiency than Hydrogen. Default **Orchestrator Executor**. | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `High` | **All plans** *(default on Free, AI Plus, standard Pro trials)* |
| **Gemini Hydrogen** (`gemini-4-hydrogen`) | **Lightweight fast fallback.** Dependable for boilerplate, package upgrades, quick scripts, routine scans, and automatic **Orchestrator Executor** fallback where Helium isn't available. | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `Medium` | **All plans** |
| **Orchestrator** (`gemini-pro-orchestrator`) | **Dual-model engineering mode.** Pairs a Planner (`Neon`, `Carbon`, `Argon`, or `Claude Opus 5.5`) with a fast Executor (`Helium`, `Hydrogen`, `Neon`, or `Claude Sonnet 5.5`) *within the same turn*. Automatically re-plans if verification fails twice or a design decision comes up. | Set per role in **Settings → Models → Orchestrator Settings** *(or `/model`)* | Planner `High` + Executor `High` | Paid AI Pro†, AI Ultra, Team, Workspace PAYG, Enterprise |
| **Claude Opus 5.5 (thinking)** | **Heavy-lift partner reasoning.** Strong alternative for large architectural refactors, nuanced specs/writing, sustained multi-file judgment, or a "second opinion" against Gemini. Usable as **Orchestrator Planner**. | `Low`, `Medium`, `High`, `Max` | `Medium` | Paid AI Pro (non-trial), AI Ultra; Business/Enterprise via admin opt-in + PAYG |
| **Claude Sonnet 5.5 (thinking)** | **Fast, crisp partner coder.** Great for iterative frontend/UI polish, targeted refactors, clean prose, and tight instruction-following. Usable as **Orchestrator Executor**. | `Low`, `Medium`, `High`, `Max` | `Medium` | Same as Claude Opus 5.5 |
| **Gemini Argon** (`gemini-4-argon`) | **Enterprise deep-work specialist.** Complex software engineering and enterprise knowledge work; usable as an Enterprise **Orchestrator Planner**. | `Low`, `Medium`, `High` | `Medium` | **Gemini Enterprise only** *(GCP Console / Gemini Platform API)* |
| **Gemini 3.8 / 3.7 / 3.6 Flash** & **Gemini 3.1 Pro** | **Legacy Enterprise models.** Available for teams with pinned Enterprise pipelines tied to the Gemini 3 series. | `Low`, `Medium`, `High` | `Medium` | **Gemini Enterprise only** |
| **Nano Banana 2** *(built-in)* | **Automatic image generation.** Powers UI mockups, web assets, and system/architecture diagrams behind the scenes *(not selectable as a chat model)*. | N/A | N/A | Built into the image tool |

*†Paid Google AI Pro plans or trials on eligible premium devices.*

---

## 2. Thinking Levels Cheat Sheet

Adjustable models let you dial reasoning depth up or down—trading response speed and quota for deeper multi-step planning:

| Level | CLI Flag | Speed / Quota Cost | When to Pick It |
| --- | --- | --- | --- |
| **Low** | `low` | Fastest / lowest | Quick lookups, syntax fixes, formatting, renaming, simple file summaries, straightforward 1-step edits. |
| **Medium** | `medium` | Balanced | Daily recurring automations (briefings, inbox triage), standard features, unit tests, well-scoped bug fixes, PR descriptions. |
| **High** | `high` | Slower / deeper | Initial workflow/prompt design, multi-file debugging, API & schema design, nuanced judgment calls *(default for **Neon** & **Helium**)*. |
| **Extra** *(Neon, Helium, Hydrogen)* / **Max** *(Claude 5.5)* | `xhigh` / `max` | Slowest / maximum budget | "Stuck for 2 hours" root-cause investigations, race conditions, security reviews, tricky migrations, or hard algorithmic puzzles. |

### Quick Rule of Thumb
1. **Default for building software across multiple files:** `Orchestrator (Neon High + Helium High/Medium)`
2. **Default for daily ops, tool loops & quick edits:** `Gemini Helium (Medium)` *(drop to `Low` for simple lookups)*
3. **Default for tricky judgment, planning & large documents:** `Gemini Neon (High)` *(bump to `Extra` when stuck)*
4. **Bring out the heavy artillery (architecture from scratch / nasty bugs):** `Gemini Carbon (High)` or `Claude Opus 5.5 (High / Max)`

---

## 3. Personal vs. Google Workspace Accounts (Why Claude Might Be Missing)

A common surprise when switching from a personal `@gmail.com` account to a business **Google Workspace** account:

* **Personal Google Accounts** (paid Google AI Pro / AI Ultra): Third-party models (**Claude Opus 5.5** and **Claude Sonnet 5.5**) are **included directly** in the model selector.
* **Google Workspace Accounts** (Team Standard, Team Premium, or Workspace PAYG):
  * Third-party models are **not included** in base seat quota and are **off by default**.
  * On non-Starter Workspace editions (Business/Enterprise Standard or Plus, or a Team plan), your Workspace administrator must turn on **third-party models** and **prepaid pay-as-you-go (PAYG) AI credits** in the **Gemini Admin Console** (`gemini.admin.google.com`). Usage is then billed per token at API pricing.
  * **Business Starter** and **Enterprise Starter** editions do **not** support third-party models even with PAYG enabled.
  * *Hybrid execution note:* When running Claude in Antigravity, lightweight first-party Gemini models still handle background client coordination (such as context summaries).

---

## 4. Real-World Model + Level Playbooks

### Playbook 1: Inbox, Calendar & Morning Briefing Automation
* **Initial setup & prompt tuning:** **Gemini Neon (`High`)** — Excels at tricky judgment calls (distinguishing real human asks from stealth CRM newsletters, catching buried meeting reschedules, setting priority rules).
* **Daily scheduled runs:** **Gemini Helium (`Medium`)** — Same 512K context window as Neon, fast across heavy Gmail/Calendar tool loops, and economical on tokens. Dial up to **`High`** only for dense multi-thread negotiations.
* **Quick one-off lookup** *(e.g., "Am I free Thursday afternoon?")*: **Gemini Helium (`Low`)** or **Gemini Hydrogen (`Low`/`Medium`)**.
* **Skip:** **Orchestrator** (adds unnecessary planner→executor hand-off overhead for a 200-word briefing) and **Carbon/Opus** (overkill).

### Playbook 2: Full-Stack Feature Build Across 5–20 Files
* **Best pick:** **Orchestrator — Planner: Gemini Neon (`High`) + Executor: Gemini Helium (`High` or `Medium`)**
* *Why it shines:* Neon explores the codebase read-only and writes a concrete plan; Helium edits files, runs builds/tests, and verifies results quickly. If verification fails twice, Neon automatically steps back in to repair the plan.
* **Alternative flavor:** **Orchestrator — Planner: Claude Opus 5.5 (`High`) + Executor: Claude Sonnet 5.5 (`Medium`)**.

### Playbook 3: Brutal Debugging, Race Conditions & Architecture from Scratch
* **Best pick:** **Gemini Carbon (`High`)** or **Gemini Neon (`Extra`)** — When *every* intermediate hypothesis needs maximum depth, stay on one frontier model instead of handing off to a lighter executor.
* **Second opinion / adversarial review:** **Claude Opus 5.5 (`High` or `Max`)** — Ask it to poke holes in your architecture doc or failing stack trace.

### Playbook 4: Rapid Boilerplate, Maintenance & Repo Chores
* **Best pick:** **Gemini Helium (`Low` or `Medium`)** — Fast execution for dependency upgrades, unit tests, CSV parsers, and README updates without planning ceremony.
* **Lightweight fallback:** **Gemini Hydrogen (`Low` or `Medium`)**.

### Playbook 5: Frontend / UI Polish & Design-to-Code
* **Best pick:** **Claude Sonnet 5.5 (`Medium` or `High`)** or **Gemini Helium (`High`)** — Fast back-and-forth visual iteration; pair with built-in **Nano Banana 2** when generating placeholder visuals or UI mockups.

### Playbook 6: Large Research, Specs & Long-Document Synthesis
* **Best pick:** **Gemini Neon (`High`)** — Uses its 512K context window for cross-document synthesis and clean structured output. Use **Claude Opus 5.5 (`Medium` or `High`)** when you want extra polish on executive narratives or PRDs.

### Playbook 7: Parallel Subagents / High-Volume Fan-Out
* **Best pick:** **Gemini Neon (`High`)** coordinating **Gemini Helium (`Medium`)** subagents — Helium is tuned specifically for parallel subagent throughput and low token waste while Neon aggregates results.

---

## 5. Safe “Always Allow” Rules for Fetching Docs & Web Data

When Antigravity runs a terminal command like `curl -sSL https://antigravity.google/docs/models.md`, it asks for your approval. If you want to stop clicking Allow every time, **scope the rule to the exact trusted domain** instead of allowing *all* `curl` commands.

Because `curl` makes outbound network calls, if **Terminal Sandboxing** is active you need **both** a command rule and a domain rule (`read_url`) in **Settings → Permissions → Tool permissions** (or `~/.gemini/antigravity-cli/settings.json`):

```json
{
  "permissions": {
    "allow": [
      "command(regex:curl\\s+-sSL\\s+https://antigravity\\.google/.*)",
      "read_url(antigravity.google)"
    ]
  }
}
```

> **Why avoid blanket `command(curl)`?** Allowing any `curl` command lets an agent fetch or POST data to *any* URL on the internet without asking—creating an unnecessary data-exfiltration risk if a prompt or web page ever contains malicious instructions. Scoping both the regex and `read_url(...)` to trusted domains keeps you safe while removing repetitive prompts.

---

## 6. Hands-On Case Study: Weekly Model Monitor Automation

AI models evolve fast. Instead of manually checking docs every week, you can build a **self-updating Weekly Model Monitor** using `/automation` (combining Guides 05 and 07):

### What It Does
Every **Monday at 9:00 AM** (pinned to your local IANA timezone, e.g., `CRON_TZ=America/Chicago 0 9 * * 1`), the automation:
1. Continues the **same Antigravity conversation** (`--reuse-conversation`) so it remembers last week's lineup.
2. Reads your local Markdown baseline (`model-releases.md`).
3. Fetches Antigravity's live model catalog and release feed (`antigravity.google/docs/models.md`, `business/models.md`, and `api/releases.json`) using narrow, scoped `curl` + `read_url(antigravity.google)` grants.
4. Runs a web search for recent **Google Gemini** API / DeepMind model releases.
5. Diffs what changed, appends a dated **What's New** entry to `model-releases.md`, updates the current lineup table, and posts a crisp summary in chat.

### How to Build It in 3 Minutes
1. Ask Antigravity (or type `/automation`):
   > *"Create a weekly automation every Monday at 9:00 AM in my local timezone that reuses one conversation, checks Antigravity's live model docs (`models.md`, `business/models.md`, `releases.json`) and Google Gemini release notes, compares against `model-releases.md` in my workspace, updates `model-releases.md`, and summarizes anything new."*
2. **Say YES to the guided test run.** This seeds your initial `model-releases.md` baseline and automatically records only the exact narrow permissions needed (workspace read/write + scoped `antigravity.google` fetches).
3. **Click Enable** on the automation card (or toggle it on in the **Automations** dashboard)—remember, every new automation starts **Disabled** by design until you opt in.

---

## Go Deeper: Official Docs & Outside Resources

- **[Choose a Model](https://antigravity.google/docs/models/)** — Live model lineup, thinking levels, Orchestrator settings, and Bring Your Own Gemini API Key (BYOK).
- **[Business & Enterprise Models](https://antigravity.google/docs/business/models/)** — Google Workspace Team, PAYG, and Gemini Enterprise model catalogs and third-party Claude setup.
- **[Effort Command (`/effort`)](https://antigravity.google/docs/cli/commands/effort/)** — Adjusting `low`, `medium`, `high`, `xhigh`, and `max` reasoning budgets in the Antigravity CLI.
- **[Antigravity Releases JSON Feed](https://antigravity.google/api/releases.json)** — Machine-readable feed of every model, App, CLI, IDE, and extension release.
- **[Permissions Reference](https://antigravity.google/docs/permissions/)** — Scoped `command(...)` and `read_url(...)` allowlist rules and `Deny > Ask > Allow` precedence.
