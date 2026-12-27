# Google Antigravity — Learning Library, Course Hub & Starter Kit

A plain-English, jargon-free documentation library, small-group face-to-face course framework, and ready-to-use starter kit for using **Google Antigravity** to run your life, inbox, calendar, and small business—without needing to be a software engineer.

Everything in this project is distilled from the live official documentation fetched directly from `antigravity.google/docs/` plus the official Codelab and Google Cloud Knowledge Worker guide.

---

## 1. Plain-English Learning Guides (`guides/`)

Read these seven concise guides in order—they map directly to the official Antigravity resources:

| Guide | Official Resource(s) Covered | Core Takeaway |
| --- | --- | --- |
| [01 — Core Mental Models](./guides/01-mental-models.md) | [Learn with Antigravity](https://antigravity.google/docs/learn/) (`how-agents-work`, `prompting`, `context-and-tokens`, `verification-and-guardrails`) | Shift from single-turn chatting to directing the 5-step agent loop with clean context and source grounding. |
| [02 — Knowledge Work Workspace Setup](./guides/02-knowledge-work-setup.md) | [Getting Started with Knowledge Work](https://antigravity.google/docs/learn/knowledge-work/) | Set up the calmer Knowledge Work layout, use Artifacts + inline comments, and master `/learn`, `/plan`, and `/grill-me`. |
| [03 — The 5 Agentic Building Blocks](./guides/03-the-5-building-blocks.md) | [Extending Antigravity](https://antigravity.google/docs/learn/extending-antigravity/) | Understand Rules, Skills, MCP Servers, Plugins, and Automations—plus a Decision Ladder so you don't over-engineer. |
| [04 — Plugins & MCP (Live Connectors)](./guides/04-plugins-and-mcp.md) | [Plugins](https://antigravity.google/docs/plugins/) & [MCP](https://antigravity.google/docs/mcp/) | How Antigravity safely connects to Gmail, Calendar, Drive, and third-party apps via OAuth and Marketplace bundles. |
| [05 — Automations, Sidecars & Permissions](./guides/05-automations-sidecars-permissions.md) | [Automations (`/automation`)](https://antigravity.google/docs/commands/automation/), [Sidecars](https://antigravity.google/docs/sidecars/) & [Permissions & Unattended Runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs/) | `/schedule` vs. `/automation`, local vs. cloud schedules, and locking in narrow scoped permissions via the test run. |
| [06 — Hands-On Lab & Blueprints](./guides/06-hands-on-lab-and-blueprints.md) | [Google Codelab: Getting Started](https://codelabs.developers.google.com/getting-started-google-antigravity) & [Google Cloud Guide: Antigravity for Knowledge Workers](https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d) | 25–30 minute guided lab + 4 real-world Knowledge Worker blueprints (Morning Brief, Draft-Only Triage, Cross-Source Synthesis, Sheet Diff Previews). |
| [07 — Models, Thinking Levels & Monitoring New Releases](./guides/07-models-thinking-levels-and-monitoring.md) | [Choose a Model](https://antigravity.google/docs/models/), [Business Models](https://antigravity.google/docs/business/models/), [Effort (`/effort`)](https://antigravity.google/docs/cli/commands/effort/), [Changelog](https://antigravity.google/docs/changelog/) & [Releases JSON](https://antigravity.google/api/releases.json) | Pick the right model and thinking level for every job, compare Orchestrator vs. single models, navigate Personal vs. Workspace Claude access, scope safe `curl` permissions, and build a Weekly Model Monitor automation. |

---

## 2. Small-Group Face-to-Face Course (`course/`)

Ready-to-teach instructor materials built for non-technical local groups (6–14 participants):

- [Course Blueprint](./course/course-blueprint.md) — Target audience, 4-week cohort vs. 1-day intensive schedules, pre-class student setup checklist, and a printable plain-English analogy cheat sheet.
- [Session 1: From Chat Box to Personal Operations Desk](./course/session-1-from-chat-to-agent.md) — Run-of-show, live demo script, Artifact + inline comment exercise, and `GEMINI.md` workshop lab.
- [Session 2: SOP Binders, Live Apps & Your Morning Automation](./course/session-2-sops-tools-and-automations.md) — Gmail/Calendar setup, manual inbox triage, saving `inbox-triage` via `/learn`, and safely configuring a scoped weekday `/automation`.

---

## 3. Ready-to-Use Starter Kit (`starter-kit/`)

Copy-pasteable templates for your own operations folder (and student handouts):

- [`GEMINI.md.template`](./starter-kit/GEMINI.md.template) — Always-on workspace handbook template (voice, VIPs, personal vs. business routing, strict draft-only policy, read-only source protection, and no-fabrication rules).
- [`skills/inbox-triage/SKILL.md`](./starter-kit/skills/inbox-triage/SKILL.md) — Reusable Skill for sorting unread mail into 4 buckets, generating a Daily Brief, and staging Gmail drafts (never sends/deletes).
- [`skills/meeting-prep/SKILL.md`](./starter-kit/skills/meeting-prep/SKILL.md) — Reusable Skill that cross-references today's Google Calendar events with recent Gmail threads and Drive docs into a one-page Meeting Prep Brief.

> **Why is there no `GEMINI.md` at the root of this folder?**  
> Keeping the template inside `starter-kit/` ensures this course-authoring workspace stays neutral and doesn't accidentally apply draft-inbox rules while you're writing or editing curriculum materials.

---

## 4. Static Website (`site/` & `build_site.py`)

This entire library compiles into a clean, mobile-friendly, zero-dependency static website inside [`site/`](./site/):

- **Student-Facing Pages:**
  - `site/index.html` — Flipped-classroom welcome & crash-course spotlights for **Plugins** and **Automations**.
  - `site/guides/` — Dedicated page for every guide (`01`–`07`), auto-discovered from `guides/*.md` with "On this page" TOC, reading time, Prev/Next navigation, and verified **Go Deeper** external links.
  - `site/starter-kit/index.html` — One-click **Copy** and **Download** buttons for `GEMINI.md.template`, `inbox-triage/SKILL.md`, and `meeting-prep/SKILL.md`.
  - `site/resources/index.html` — Master directory of all verified official Antigravity docs, Google Codelab, Google Cloud Knowledge Worker guide, and open standards (`agentskills.io`, `modelcontextprotocol.io`).
- **Top-Right `Admin` Button (`site/admin/`):**
  - Houses the **Flipped-Classroom Instructor Suite** (`course-blueprint.html`, `lab-1.html`, `lab-2.html` with print-friendly PDF styling) kept out of the main student menu, plus **Backend Tools** and a clearly marked *Disabled* stub for future AI / local-LLM integrations.

### Rebuild or Extend the Site
1. Drop a new Markdown file into `guides/` (for example, `guides/08-team-workflows.md`).
2. Rebuild and preview locally:
   ```bash
   python3 build_site.py
   python3 -m http.server 8000 -d site
   ```
   *(All internal links use relative paths, so `site/` also works directly via `file://`, GitHub Pages, Cloudflare Pages, or any static host.)*

---

## 5. Your Next 3 Hands-On Moves

1. **Create your separate ops desk folder:** Make a folder like `command-desk/` or `my-ops/` with `sources/` and `briefs/` subfolders, switch the desktop App to **Knowledge Work** layout (personal accounts: `Settings → General → Interface Layout`), and copy [`starter-kit/GEMINI.md.template`](./starter-kit/GEMINI.md.template) into its root as `GEMINI.md`.
2. **Run one manual inbox triage & save it as a Skill:** Inside that new ops folder, copy [`starter-kit/skills/inbox-triage/SKILL.md`](./starter-kit/skills/inbox-triage/SKILL.md) into `.agents/skills/inbox-triage/SKILL.md` (or run triage manually once and type `/learn` to capture your exact style).
3. **Schedule your weekday morning pass:** Run `/automation` inside your ops folder (e.g., *every weekday at 7:30 AM in your local timezone*), **say yes to the guided test run** so scoped permissions are recorded, inspect the paused job in **Automations**, and toggle it on. *(Next up: add `meeting-prep`!)*

---

## License & Credits

Except for the third-party material described below, this project is licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). You can copy, change, teach from, and share it, including commercially, as long as you give credit, link to the license, and say what you changed. The full terms are in [LICENSE](./LICENSE).

Suggested credit: "Antigravity Crash Course by [jschenzel](https://github.com/jschenzel/antigravity-crash-course), CC BY 4.0."

**Third-party material**

- Guide 06 adapts Google's codelab [Getting Started with Google Antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity), which is licensed under CC BY 4.0 (code samples under Apache 2.0). It was rewritten as a shorter lab for non-technical learners.
- Guide 06 also adapts ideas from John O'Donnell's article [Using Google Antigravity as a Knowledge Worker Tool](https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d). Any material from that article stays under its author's terms and is not covered by this license.
- Google's documentation and other linked resources have their own terms.

This is an independent project. It is not affiliated with, sponsored by, or endorsed by Google. Product names belong to their owners.
