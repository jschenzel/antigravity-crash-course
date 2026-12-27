# 03 — The 5 Agentic Building Blocks (and When to Use Each)

**Official source:** [Extending Antigravity](https://antigravity.google/docs/learn/extending-antigravity/)  
**Core goal:** Know which piece to reach for so you never over-engineer simple tasks.

---

## 1. The Five Building Blocks Under the Surface

Once you separate these five pieces, Antigravity's entire architecture clicks in about two minutes:

| Building Block | File / Location | Everyday Analogy | When It Loads | Best For |
| --- | --- | --- | --- | --- |
| **1. Rules** | `GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md` | **Employee handbook & style guide** | Always on (or triggered by topic/file) | Tone, writing voice, VIP contacts, hard safety guardrails (*"Never send emails automatically"*). |
| **2. Skills** | `.agents/skills/<name>/SKILL.md` | **SOP binder on the shelf** | On demand (only title & short description sit in memory until needed, or called via `/<name>`) | Repeatable multi-step routines like Inbox Triage, Meeting Prep, or Weekly Review. |
| **3. MCP Servers** | Managed via Plugins or `mcp_config.json` | **Live keycard / phone line to another app** | Tools are lazy-loaded when needed | Reading/acting inside Gmail, Calendar, Drive, Docs, Sheets, Notion, etc. without copy-pasting. |
| **4. Plugins** | Installed from Marketplace (or `plugins/<name>/`) | **The shipping box** | Enabled/disabled as one bundle | Installing Skills + MCP connections + Rules + custom subagents + hooks in one click. |
| **5. Automations & Schedules** | `/automation` (persistent sidecar) or `/schedule` (in-chat timer) | **Scheduled assistant vs. kitchen timer** | Fires automatically on a timer or cron schedule | Morning inbox digests, weekly calendar audits, and same-day follow-up reminders. |

> **Three bonus companions you may see mentioned in the docs (optional later):**
> - **Hooks** (`hooks.json`): Automatic safety checks that always run before/after a tool call (like blocking edits to an archive folder).
> - **Custom Subagents** (`.agents/agents/*.md`): Specialist helper personas with narrow instructions and tools.
> - **MCP Apps**: Clickable visual panels inside the Antigravity App paired with an MCP tool (for quick one-off charts/dashboards without MCP, use `/generative_ui`).

---

## 2. Start Simple: The Decision Ladder

Start at the top and only step down when the simpler option isn't enough:

1. **Can a regular chat prompt solve it once?** → Just ask in chat. No setup required.
2. **Do you keep repeating the same tone, rule, or safety boundary?** → Save it as a **Rule** (`GEMINI.md` or `/learn`).
3. **Is it a multi-step routine you do every day or week?** → Save it as a **Skill** (`SKILL.md` or `/learn`).
4. **Does it need live access to Gmail, Calendar, Drive, or another app (no copy-pasting)?** → Add its **Plugin** from the Marketplace (which brings the **MCP** connection with it).
5. **Should it run automatically before you even sit down?** → Wrap it in an **`/automation`**.
6. **Want to give the whole setup to a teammate or student in one click?** → Bundle it into a **Plugin** (the shipping box).

---

## 3. One Real Workflow, Every Building Block Together

Picture a **Morning Operations Routine** for a small business owner or consultant:

1. **Rule (`GEMINI.md`):** *"Write in a direct, warm tone. Prioritize VIP clients and active leads over newsletters. Ground every claim in an email or doc. Never send emails—only create Gmail drafts."*
2. **MCP Connection (via official Google Workspace plugins):** Gives Antigravity live, permission-checked access to **Gmail**, **Google Calendar**, and **Google Drive**.
3. **Skill (`inbox-triage/SKILL.md`):** Holds the exact checklist for sorting unread mail into 4 buckets (Urgent/VIP, Business Leads, Action Needed, Newsletters/FYI), summarizing them into a concise Daily Brief, and drafting replies for the top items.
4. **Automation (`/automation`):** Runs that Skill every weekday at 7:30 AM local time so the Daily Brief and Gmail drafts are waiting when you open your laptop.
5. **Plugin (later, if sharing):** Packages the rules, skills, and connectors into a single installable bundle for your team or course cohort.

---

## 4. Common Beginner Mix-Ups (Cleared Up)

### Skill vs. MCP Server
- **MCP opens the door** to an app (e.g., *"I can read and draft Gmail"*).
- **A Skill teaches the habit** (e.g., *"Here is how I triage my morning inbox and write my replies"*).
- They work best as a pair. You don't need MCP if you're only working on local PDFs and folders—start with a Skill alone.

### Writing Skills by Hand vs. `/learn`
You never have to write `SKILL.md` from scratch! Run through a task manually in chat once, tweak the output until you love it, and type:
```text
/learn Turn our inbox triage workflow into a reusable skill.
```
Antigravity drafts the Skill for you to review and approve. Next time you spot an edge case, run `/learn` again—it **updates the existing skill in place** rather than creating duplicates.

### A Plugin Isn't Extra Magic Software
Think of a **Plugin** purely as a **shipping box**. It doesn't introduce a new AI power—it just packages Skills, MCP connections, Rules, hooks, custom agents, or (for local plugins) sidecars so you can install, toggle, or share them cleanly as one unit.

---

## Go Deeper: Official Docs & Outside Resources

- **[Extending Antigravity](https://antigravity.google/docs/learn/extending-antigravity/)** — The official decision guide comparing built-in tools, Skills, MCP, MCP Apps, Sidecars, and Plugins.
- **[Rules](https://antigravity.google/docs/rules/)** — How `GEMINI.md`, `AGENTS.md`, and `.agents/rules/*.md` activation modes (`always_on`, `glob`, `model_decision`, `manual`) work.
- **[Skills](https://antigravity.google/docs/skills/)** — Folder layout, `SKILL.md` frontmatter, and progressive disclosure explained.
- **[Hooks](https://antigravity.google/docs/hooks/)** — Automatic checks that always fire before or after a tool call (deterministic guardrails).
- **[Subagents & Custom Agents](https://antigravity.google/docs/subagents/)** — Creating focused helper roles for research, audits, or repeatable checks.
- **[Customization Discovery](https://antigravity.google/docs/customization-discovery/)** — Where Antigravity looks for Rules, Skills, and Plugins—and how to troubleshoot one that isn't loading.
- **[Agent Skills Open Standard](https://agentskills.io/home)** *(outside resource)* — The open specification that Antigravity Skills (`SKILL.md`) are built on, making your SOPs portable.
- **[Google Agent Skills on GitHub](https://github.com/google/skills/tree/main/plugins/cloud/google-cloud-developer)** *(outside resource)* — Real-world examples of published `SKILL.md` packages for inspiration.
