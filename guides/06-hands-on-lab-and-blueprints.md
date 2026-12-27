# 06 — Hands-On Lab & Real-World Knowledge Worker Blueprints

**Official sources:**  
- [Google Codelab: Getting Started with Google Antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity) *(platform walkthrough & core mechanics)*  
- [Google Cloud Guide: Using Google Antigravity as a Knowledge Worker Tool](https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d) *(John O'Donnell — Knowledge Work blueprints & grounding rules)*

> **Note:** This guide adapts the hands-on walkthrough and real-world templates from both resources into a single jargon-free practice lab you can finish in **25–30 minutes**.

---

## Part 1: 25-Minute Hands-On Lab (From Zero to Working Morning Assistant)

### Minute 0–5: Create Your Calm Command Desk
1. Open the desktop **Antigravity App**.
2. On a personal account, switch to **Settings → General → Interface Layout → Knowledge Work**.
3. Create a clean folder on your computer—for example, `command-desk/` or `my-ops/`. Add two subfolders inside it: `briefs/` and `sources/` (keep `sources/` read-only by habit).
4. In Antigravity, open the project menu → **New Project → Add Folder** → pick that folder → **Create**.

### Minute 5–10: Add Your Always-On Guardrails (`GEMINI.md`)
Copy [`starter-kit/GEMINI.md.template`](../starter-kit/GEMINI.md.template) into the root of your new ops folder as **`GEMINI.md`**, and spend 3 minutes filling in:
- Your writing voice (short, warm, direct, etc.)
- Your VIP contacts or key client domains
- How to separate personal emails from business inquiries
- Keep the **strict draft-only policy** and **no-fabrication / source-grounding rules** intact

### Minute 10–15: Connect Gmail & Google Calendar
1. Click **Plugins** in the left sidebar → **Marketplace**.
2. Add **Gmail** and **Google Calendar** (and **Google Drive** if you want document context too).
3. Complete browser OAuth sign-in when prompted. Check **Plugins → Installed** to confirm they show connected.

### Minute 15–22: Run Your First Triage Manually → Save as a Skill
1. Run this prompt in chat (using a small window first, like the last 24 hours):
   ```text
   Look at my unread Gmail messages from the last 24 hours. Categorize them into:
   1. Urgent / VIP
   2. Business Leads & Inquiries
   3. Action Needed (non-urgent)
   4. Newsletters / FYI

   Produce a concise Daily Brief as an artifact with the sender, email subject, and recommended next step for each item. For Urgent/VIP and Business Leads, create a Gmail draft reply in my voice (never send anything). Cite every email subject clearly.
   ```
2. Review the Artifact. Use **inline comments** to tweak anything you want tighter (e.g., *"Shorten newsletter summaries to one bullet"* or *"Always flag invoices under Action Needed"*). Send `Apply my comments`.
3. Once you love the output, lock it in as a reusable Skill:
   ```text
   /learn Save this inbox triage workflow as a reusable skill named inbox-triage inside this workspace.
   ```
   Review the proposed `SKILL.md` and approve it. *(Or copy our ready-made [`starter-kit/skills/inbox-triage/SKILL.md`](../starter-kit/skills/inbox-triage/SKILL.md).)*

### Minute 22–30: Test-Drive an Automation
1. In the same workspace, type:
   ```text
   /automation every weekday at 7:30am in my local timezone, run my inbox-triage skill for unread mail from the last 24 hours and save the Daily Brief in briefs/ plus pre-staged Gmail drafts (never send).
   ```
2. Walk through the quick Q&A and **say YES to the test run** so Antigravity records the exact scoped permissions (read mail + create draft—not send).
3. Open the **Automations** tab. Confirm your new job is listed under **Paused**, inspect the permissions, toggle it **On** when comfortable, and remember to keep **Prevent sleep** enabled for local runs.

---

## Part 2: Four Ready-to-Adapt Knowledge Worker Blueprints

Adapted from the Google Cloud *Antigravity for Knowledge Workers* guide—each one avoids coding jargon and keeps humans firmly in the approval seat.

### Blueprint 1: Morning Calendar + Gmail + Drive Prep Brief
- **Problem:** Jumping into back-to-back calls without remembering last week's emails or where the shared notes live.
- **Inputs:** Today's Google Calendar events + recent Gmail threads from attendees + related Google Drive docs.
- **Output:** A one-page Artifact (or file in `briefs/YYYY-MM-DD-meeting-prep.md`) showing:
  - Time, meeting title, and attendees
  - Last touchpoint / open commitments (citing email subject or Doc title)
  - 2–3 sharp questions or decisions needed today
  - Missing details flagged as *"Not specified in sources"*
- **Starter template:** [`starter-kit/skills/meeting-prep/SKILL.md`](../starter-kit/skills/meeting-prep/SKILL.md).

### Blueprint 2: Inbox Triage to Gmail Drafts (Strict Draft-Only)
- **Problem:** Morning inbox overload where high-value leads sit buried under receipts and newsletters.
- **Inputs:** Unread Gmail messages (last 24 hours or since last run).
- **Output:** Categorized Daily Brief + pre-staged **Gmail Drafts** waiting for human click-to-send.
- **Guardrail:** Rule explicitly forbids sending, deleting, or archiving emails automatically.
- **Starter template:** [`starter-kit/skills/inbox-triage/SKILL.md`](../starter-kit/skills/inbox-triage/SKILL.md).

### Blueprint 3: Cross-Source Synthesis (Messy Folder → Clean Scorecard)
- **Problem:** Vendor proposals, meeting notes, and PDFs scattered across your computer and Google Drive.
- **Inputs:** Local files in `sources/` (treated as read-only) + shared Google Docs.
- **Output:** A structured Markdown brief or CSV comparison table in `briefs/` citing the exact source file for every number, price, owner, and date.
- **Rule to enforce:** *"Never invent missing numbers. Write 'Not specified in sources' and prefix interpretations with `[Inference]`."*

### Blueprint 4: Safe Spreadsheet / Tracker Update Preview
- **Problem:** Updating a shared Google Sheet tracker without accidentally overwriting good rows or formulas.
- **Inputs:** New emails or meeting notes + the target Google Sheet link.
- **Output:** A **diff preview table** in an Artifact first (*Row | Current Value | Proposed Value | Source Citation*). Only apply updates to the Sheet **after** you review and approve the preview table.

---

## Part 3: Three Grounding Rules Worth Putting in Every Business Workspace

Borrowed straight from the Knowledge Worker playbook:
1. **Ground every claim:** Cite local filenames, email subjects, or Google Doc titles for every metric, date, or decision. Prefix unverified interpretations with `[Inference]`.
2. **Never fabricate gaps:** If pricing, owners, deadlines, or terms are missing from the sources, write *"Not specified in sources"* instead of guessing.
3. **Protect raw sources:** Keep `sources/` and original templates read-only. Write drafts to Artifacts or `briefs/`, and keep outbound emails strictly in **Drafts**.

---

## Go Deeper: Official Docs & Outside Resources

- **[Google Codelab: Getting Started with Google Antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity)** *(outside resource)* — Hands-on Google Codelab walking through setup, projects, MCP approvals, and your first Skill.
- **[Google Cloud Guide: Using Google Antigravity as a Knowledge Worker Tool](https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d)** *(outside resource)* — John O'Donnell's blueprints for Knowledge Work rules, skills, Google Workspace connectors, and automations.
- **[Official Lab: Draft a Launch Brief from Messy Files](https://antigravity.google/docs/learn/draft-a-launch-brief/)** — Sample-folder practice exercise built for the Knowledge Work layout.
- **[Official Lab: Build an Interactive Quarterly Review Hub](https://antigravity.google/docs/learn/build-interactive-quarterly-review/)** — Turn scattered Drive, Sheets, and Gmail items into a clickable review hub.
- **[Commands & Shortcuts Cheat Sheet](https://antigravity.google/docs/cheatsheet/)** — Quick reference card for slash commands, `@`-mentions, shortcuts, and customizations.
- **[Plans, Quotas & Availability](https://antigravity.google/docs/plans/)** — Compare what's included across Free, Google AI Plus, Google AI Pro, and Google AI Ultra (including cloud automations).
