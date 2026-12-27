# Antigravity & Google Gemini Model Releases Tracker

**Last Checked:** 2026-12-26 (Initial Baseline)  
**Sources:** `antigravity.google/docs/models.md`, `antigravity.google/docs/business/models.md`, `antigravity.google/api/releases.json`, Google Gemini API / DeepMind release notes.

---

## Changelog

### 2026-12-26 — Initial Baseline Captured
* **Latest Antigravity model launch:** **Gemini Helium** (`gemini-helium`, released **2026-12-18**) — now available on all plans, default on Free/Plus/standard Pro trials, and default **Orchestrator Executor** (`Low`, `Medium`, `High` default, `Extra`).
* **Recent Antigravity frontier lineup:** **Gemini 4 Neon** (2026-11-18), **Gemini 4 Hydrogen** (2026-11-12), **Gemini 4 Carbon** (2026-11-10), **Gemini 4 Argon** (2026-10-13, Enterprise-only), plus **Claude Opus 5.5 (thinking)** and **Claude Sonnet 5.5 (thinking)** (`Low`, `Medium`, `High`, `Max`).
* **Recent Google Gemini API releases (Dec 2026):** **Gemini Helium** (Dec 18), **Gemini Transcribe 1** (`gemini-transcribe-1`, Dec 10), **Gemini 4 Live** (`gemini-4-live`, Dec 2), plus **Gemini Decision 1** (`gemini-decision-1`, Nov 11).

---

## Current Antigravity Models

| Model | CLI / API ID | Best Role | Thinking Levels | Default | Workspace (Team / PAYG) & Plan Availability |
| --- | --- | --- | --- | --- | --- |
| **Gemini Neon** | `gemini-4-neon` | Balanced frontier flagship, complex agentic workflows, 512K context, default **Orchestrator Planner** | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `High` | Included on Paid AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Enterprise |
| **Gemini Carbon** | `gemini-4-carbon` | Deepest single-model reasoning, architecture from scratch, hard debugging, science & security | `Low`, `Medium`, `High` | `Medium` | Included on Paid AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Enterprise |
| **Gemini Helium** | `gemini-helium` | Fast high-efficiency everyday workhorse, tool-heavy loops, parallel subagents, 512K context, default **Orchestrator Executor** | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `High` | **All plans** (default on Free, AI Plus, standard Pro trials) |
| **Gemini Hydrogen** | `gemini-4-hydrogen` | Fast dependable fallback for routine scans, boilerplate, quick scripts, Orchestrator Executor fallback | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | `Medium` | **All plans** |
| **Orchestrator** | `gemini-pro-orchestrator` | Dual-model engineering mode: Planner (`Neon`/`Carbon`/`Argon`/`Claude Opus 5.5`) + Executor (`Helium`/`Hydrogen`/`Neon`/`Claude Sonnet 5.5`) in one turn | Configured per role | Planner `High` + Executor `High` | Paid AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Enterprise |
| **Claude Opus 5.5 (thinking)** | `claude-opus-5-5-<level>` | Heavy-lift architectural refactoring, nuanced specs/writing, second-opinion audits; Orchestrator Planner option | `Low`, `Medium`, `High`, `Max` | `Medium` | Paid AI Pro (non-trial), AI Ultra; **Workspace/Enterprise requires admin opt-in + PAYG credits** (not on Business/Enterprise Starter) |
| **Claude Sonnet 5.5 (thinking)** | `claude-sonnet-5-5-<level>` | Fast iterative coding, frontend/UI polish, targeted refactors; Orchestrator Executor option | `Low`, `Medium`, `High`, `Max` | `Medium` | Same as Claude Opus 5.5 |
| **Gemini Argon** | `gemini-4-argon` | Enterprise deep software engineering & knowledge work; Enterprise Orchestrator Planner option | `Low`, `Medium`, `High` | `Medium` | **Gemini Enterprise only** (GCP Console / Gemini Platform API) |
| **Gemini 3.8 / 3.7 / 3.6 Flash** & **Gemini 3.1 Pro** | `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.1-pro-preview` | Legacy Enterprise Flash & Pro models for pinned pipelines | `Low`, `Medium`, `High` | `Medium` | **Gemini Enterprise only** |
| **Nano Banana 2** *(built-in)* | — | Automatic image generation (UI mockups, app assets, system diagrams) | N/A | N/A | Built into the image tool (non-selectable) |

*†Paid Google AI Pro plans or trials on eligible premium devices.*

---

## Recent Google Gemini Releases (Outside / Alongside Antigravity)

| Model | Model ID | Release Date | Highlights |
| --- | --- | --- | --- |
| **Gemini Helium** | `gemini-helium` | 2026-12-18 | High-efficiency fast model (1M context on Gemini API, 40%+ fewer output tokens than Hydrogen, 5 thinking levels: `minimal`–`xhigh`). |
| **Gemini Transcribe 1** | `gemini-transcribe-1` | 2026-12-10 | Specialized audio transcription (up to 8h audio, word timestamps, 8-speaker diarization, 93 languages, 1,000-term custom vocab). |
| **Gemini 4 Live** | `gemini-4-live` | 2026-12-02 | Real-time voice/video Live API model unifying low-latency dialogue and configurable background thinking (`thinking_level`), 2,000+ voices. |
| **Gemini Decision 1** | `gemini-decision-1` | 2026-11-11 | Fast calibrated binary/categorical/rubric decisions across multimodal inputs with zero output tokens (Decisions API). |
