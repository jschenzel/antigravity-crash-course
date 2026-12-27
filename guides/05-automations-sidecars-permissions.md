# 05 — Automations, Sidecars & Unattended Permissions

**Official sources:** [Automation command (`/automation`)](https://antigravity.google/docs/commands/automation/) · [Sidecars](https://antigravity.google/docs/sidecars/) · [Permissions and unattended runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs/)  
**Core goal:** Run hands-free morning briefs and weekly check-ins safely—without surprises or blanket permissions.

---

## 1. `/schedule` vs. `/automation` (Don't Mix These Up)

Both run work on a timer, but they live at completely different levels:

| Feature | `/schedule` (Kitchen Timer) | `/automation` (Standing Assistant) |
| --- | --- | --- |
| **Plain-English Idea** | "Remind me inside *this* chat in 30 minutes (or check again later today)." | "Every weekday at 7:30 AM, wake up on your own and prep my morning brief." |
| **How Long It Lasts** | Only while this conversation stays open | Persists across App restarts until you pause or turn it off |
| **Conversation Context** | Wakes your *existing* chat with full memory | `/automation` starts a **fresh conversation** each run by default *(local App automations can be switched to reuse the same conversation)* |
| **Where It Runs** | App, CLI, IDE extensions | **Antigravity App** (local) and **Antigravity Web** (cloud) |
| **Permissions** | Uses the current chat's permissions | Uses narrow, pre-approved **scoped grants**—anything else is **automatically blocked** |
| **Where It Lives** | Active task inside the current chat | **Automations** tab (saved locally at `~/.gemini/config/sidecars/<id>/sidecar.json`, or in your cloud environment on Web) |

---

## 2. How `/automation` Setup Works (Step by Step)

You never have to write technical schedule code (`cron`) or config files by hand. Just type `/automation` (or include your request inline, e.g., `/automation every weekday at 7:30 AM Central time, run my inbox-triage skill and summarize unread emails plus Gmail drafts`), or click **Create with Prompt** in the **Automations** tab.

Antigravity walks you through five short steps:

1. **Choose a cadence:** Hourly, Daily, Weekly, or Custom schedule.
2. **Confirm day, time, and timezone:** Antigravity pins the exact timezone (e.g., `CRON_TZ=America/Chicago 30 7 * * 1-5`) so daylight saving time never surprises you.
3. **Refine a self-contained prompt:** Because a scheduled run may start with zero chat history, Antigravity rewrites your task so every folder, skill, and output format is crystal clear.
4. **Run the guided test pass (CRITICAL):** Antigravity asks if you want to run the task **once right now** in your current chat. **Say yes.** As it runs, it records the *exact* narrow permissions the job actually needed (instead of broad wildcard access).
5. **Review & enable:** New automations always start **Paused** in the **Automations** tab. Review the schedule, prompt, model (Flash by default; Flash Lite, Flash, or Pro selectable), and recorded permissions—then toggle it **On** and click **Run Now** once to confirm.

---

## 3. Why Unattended Permissions Matter So Much

When you're sitting at your computer, Antigravity can pause and ask *"Is it okay to create this Gmail draft?"*

When an automation runs at 7:30 AM while you're making coffee, **nobody is there to click Allow**. So Antigravity enforces a strict safety rule:

> **Anything not pre-approved for an unattended run is automatically denied.** It will *never* stall waiting for you or silently grab extra access.

### Permission Levels at a Glance
| Preset (App) | What It Does | Best For |
| --- | --- | --- |
| **Request Review** *(default)* | Pauses before risky/outside-folder/write actions. | Everyday supervised work & sensitive files. |
| **Auto** *(personal accounts)* | Runs safe actions automatically; pauses on risky ones. | Faster supervised daily workflows. |
| **Turbo** | Disables the safety sandbox and skips most prompts *(explicit `Deny` rules still apply)*. | Isolated test folders only—**never** recommend for everyday inbox/business ops. |

**Priority Rule:** `Deny` **always** overrides `Ask`, which **always** overrides `Allow`.

### Good Scoped Grants vs. Overbroad Grants
When reviewing a paused automation's recorded permissions, look for **specific, named grants** like:
- Reading/writing only the specific ops folder you picked
- Calling only the specific Gmail/Calendar tools needed (read inbox + create draft—**not** send or delete)

If an automation ever asks for blanket access across everything, pause and tighten the prompt or permissions before turning it on.

---

## 4. Local Automations vs. Cloud Automations

- **Local Automations (Antigravity App):**
  - Run right on your computer.
  - Your computer needs to be **powered on, awake, and online**.
  - Turn on **Prevent sleep** (and **Keep in menu bar** if you close app windows) under **Settings → General → Application**.
  - Can be configured to use **Same conversation each run** or **New conversation each run**.
- **Cloud Automations (Antigravity Web / Remote Agents):**
  - Keep running even when your laptop is closed or offline.
  - Require **Google AI Pro**, **Google AI Ultra**, or an eligible work plan with *Hosted remote agents* enabled (not available on Free or Google AI Plus).
  - Always start a **fresh, stateless conversation** on each run.

---

## 5. Crash Course: 5 High-Value Automations to Try First

Start with **read-only or draft-only** jobs that save real mental energy every week:

1. **Weekday Morning Inbox Triage (7:30 AM Mon–Fri)**  
   Runs `inbox-triage` on the last 24 hours of unread Gmail, writes `briefs/YYYY-MM-DD-inbox-triage.md`, and stages draft-only replies for Urgent/VIP and Business Leads.
2. **Pre-Meeting Prep Brief (8:00 AM Mon–Fri)**  
   Runs `meeting-prep` across today's Google Calendar + recent Gmail threads + Drive notes so you walk into every call prepared.
3. **Friday Weekly Wins & Open Loops Digest (4:00 PM Fri)**  
   Scans the week's `briefs/` folder and recent sent/unread threads to summarize finished work, stalled follow-ups, and Monday's top 3 priorities.
4. **Monthly Receipt & Subscription Audit (1st of Month, 9:00 AM)**  
   Searches Gmail for `"receipt"`, `"invoice"`, or `"renewal"` from the past 30 days and outputs a clean review table citing each email subject (flags missing amounts as *Not specified in sources*).
5. **Stale Project Folder Check (Mondays, 9:00 AM)**  
   Reviews your local ops folders (read-only) and flags draft documents or open checklists untouched for 14+ days so nothing quietly slips through the cracks.

> **Golden Rule:** Always test the prompt manually once first, then run `/automation` and **say YES to the guided test pass** so narrow permissions are recorded cleanly.

---

## 6. What Are Sidecars? (Plain-English Version)

Under the hood, an **automation** is simply a user-friendly **Sidecar**—a small background helper that lives beside the Antigravity App and wakes up on a schedule (or reacts to an event, like a new file arriving).

- **You rarely need to touch sidecar files directly.** Using `/automation` creates and manages them for you cleanly in the **Automations** tab.
- **Safety note for custom plugins:** Only *global* plugins (`~/.gemini/config/plugins/`) can include background sidecars (workspace plugins in `.agents/plugins/` never run them). If a plugin bundles a sidecar that requests permissions or setup values, Antigravity keeps the entire plugin **Disabled** until you explicitly review and approve it.
- **Where logs live (for troubleshooting):** Runtime logs and event history stay under `~/.gemini/antigravity/sidecar_data/<sidecarId>/logs/`.

---

## Go Deeper: Official Docs & Outside Resources

- **[Automation Command (`/automation`)](https://antigravity.google/docs/commands/automation/)** — Official walkthrough of `/automation`, local vs. cloud availability, timezone pinning (`CRON_TZ`), and paused-by-default safety.
- **[Schedule Command (`/schedule`)](https://antigravity.google/docs/commands/schedule/)** — Setting one-time timers and recurring check-ins inside an active conversation.
- **[Sidecars Docs](https://antigravity.google/docs/sidecars/)** — How scheduled and event-driven background helpers work under the hood (including `sidecar.json` and plugin sidecars).
- **[Permissions and Unattended Runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs/)** — Decision guide comparing Request Review, Auto, Turbo, `/schedule`, `/automation`, and `agy -p`.
- **[Permissions Reference](https://antigravity.google/docs/permissions/)** — Full explanation of `Deny > Ask > Allow` rules across files, commands, URLs, and MCP tools.
- **[Terminal Sandbox](https://antigravity.google/docs/sandbox/)** — How Antigravity isolates local commands from sensitive files and unapproved network access.
- **[Remote Agents (Cloud Automations)](https://antigravity.google/docs/remote-agents/)** — Running cloud automations when your laptop is closed or offline (requires Pro, Ultra, or eligible work plan).
- **[Working Remotely](https://antigravity.google/docs/learn/working-remotely/)** — Comparing Remote Control, Remote Agents, and SSH workflows.
