# Session 2: SOP Binders, Live Apps & Your Morning Automation

**Modules Covered:** Module 3 (Plugins, MCP & `SKILL.md` SOPs) + Module 4 (Unattended Permissions & `/automation`)  
**Total Duration:** ~3 hours (or two 90-minute weeks)  
**Prerequisite:** Students finished Session 1 (`my-command-desk/` folder + `GEMINI.md`).

---

## Run-of-Show Timeline

| Time | Block | Type | Goal |
| --- | --- | --- | --- |
| **0:00–0:15** | Quick Wins & The 5 Building Blocks Review | Whiteboard recap | Lock in Rules vs. Skills vs. MCP vs. Plugins vs. Automations |
| **0:15–0:40** | Lab 3: Connecting Gmail, Calendar & Drive Safely | Guided hands-on | Install official plugins, complete OAuth, verify status |
| **0:40–1:15** | Manual Inbox Triage → Refine Once | Guided hands-on | Run triage on last 24h, inspect Artifact + Gmail Drafts |
| **1:15–1:30** | **Break** | — | Check plugin connections & help stragglers |
| **1:30–1:55** | Turning a Routine into a `SKILL.md` SOP (`/learn`) | Demo + hands-on | Save `inbox-triage` as a reusable Skill |
| **1:55–2:30** | Lab 4: `/automation` & Scoped Permissions | Demo + hands-on | Build weekday Morning Brief, run test pass, inspect Paused job |
| **2:30–2:50** | Bonus Layer: Meeting Prep Skill + Future Ideas | Demo | Preview `meeting-prep` (Calendar + Gmail + Drive) |
| **2:50–3:00** | Graduation Checklist & Q&A | Wrap-up | Local vs. Cloud automations, Prevent Sleep reminder |

---

## Whiteboard Recap (0:00–0:15)

Draw 5 columns across the board and fill them in with the class calling out the analogies:
1. **Rules (`GEMINI.md`)** → Employee Handbook *(built in Session 1!)*
2. **Skills (`SKILL.md`)** → SOP Binders on the shelf
3. **MCP Servers** → Live keycard to Gmail/Calendar/Drive
4. **Plugins** → The shipping box that installs them in one click
5. **`/schedule` vs. `/automation`** → Kitchen timer vs. Standing morning appointment

---

## Lab 3: Connect Gmail & Calendar Safely (0:15–0:40)

Lead the room step-by-step:
1. Open **Plugins** in the left sidebar → **Marketplace**.
2. Click **`+`** to add **Gmail** and **Google Calendar** (optional: **Google Drive**).
3. Remind everyone: *"Installing doesn't give it permission to send anything. You're going to see a standard Google sign-in window, and we always check approval cards before clicking Allow."*
4. Complete OAuth sign-in on first prompt or via **Plugins → Installed**.
5. **Quick smoke check:** Ask in chat:
   ```text
   List my next 3 events on Google Calendar today (read-only). Don't change anything.
   ```
   *(Fallback for IT-blocked work accounts: use the sample email PDFs in `sources/` so they still complete the Skill and Automation labs!)*

---

## Guided Hands-On: Manual Inbox Triage First (0:40–1:15)

**Teaching principle:** *Never automate a task you haven't run manually once and liked.*

1. Have everyone run this prompt inside `my-command-desk/`:
   ```text
   Check my unread Gmail messages from the last 24 hours.
   Group them into:
   1. Urgent / VIP
   2. Business Leads & Inquiries
   3. Action Needed (non-urgent)
   4. Newsletters / FYI

   Put a concise Daily Brief in an Artifact (sender, email subject, and suggested next step).
   For the top 1–2 Urgent/VIP or Business Lead emails only, create a Gmail draft reply in my voice.
   Remember my GEMINI.md rule: NEVER send or delete any email.
   ```
2. **Walk the room** while students inspect:
   - Did the Artifact cite real subjects?
   - Open Gmail in their browser → look inside **Drafts** → confirm the reply is sitting safely waiting for human review (nothing sent!).
3. Have each student tweak one thing using **inline comments** (e.g., *"I don't need summaries of receipts"* or *"Put newsletters in one single bullet list"*).

---

## Turning It Into a Reusable SOP Binder (1:30–1:55)

Now deliver the "Aha!" moment:
1. Explain: *"Notice we just typed a 10-line instruction. We never want to type that again."*
2. Run:
   ```text
   /learn Turn our inbox triage workflow into a reusable skill named inbox-triage inside this workspace.
   ```
3. Show students the proposed `SKILL.md` card in the Artifact panel before they approve it. Point out just **two things**:
   - The short **description** at the top (*"That's the label on the binder spine—Antigravity reads only that line until you need it!"*).
   - The step-by-step checklist underneath.
4. *(Optional shortcut)* Share [`../starter-kit/skills/inbox-triage/SKILL.md`](../starter-kit/skills/inbox-triage/SKILL.md) for anyone who wants a polished reference copy.
5. **Test invoking it:** Open a **New Conversation** and simply type `/inbox-triage` (or *"Run my inbox triage for today"*).

---

## Lab 4: Your First Scoped `/automation` (1:55–2:30)

### Crucial Safety Framing (Before Anyone Types `/automation`)
Draw a locked door on the board and write:
> **"Unattended runs BLOCK anything not pre-approved."**

Explain why: *"If you walk away and nobody is there to click Allow, Antigravity refuses to guess. That's why we ALWAYS say YES to the guided test run during setup—it writes down the exact narrow permissions needed (like lobby + mailroom, NOT the safe)."*

### Step-by-Step Build
1. Type in chat:
   ```text
   /automation every weekday at 7:30am in my local timezone, run my inbox-triage skill for unread mail from the last 24 hours, save the Daily Brief to briefs/, and stage Gmail drafts only (never send).
   ```
2. Walk through the Q&A prompts (cadence → day/time/timezone → self-contained prompt).
3. **Say YES to the guided test run** when Antigravity asks. Watch it record narrow, scoped grants.
4. Open the **Automations** tab in the left sidebar:
   - Point out that **new automations always start PAUSED**.
   - Have each student inspect the recorded permissions and schedule (verify timezone!).
   - Show the **Model** dropdown (Flash default; Flash Lite / Flash / Pro).
   - Explain the **Prevent sleep** & **Keep in menu bar** toggles (`Settings → General → Application`) for local runs—and mention that **cloud automations** (when the laptop is closed) require Google AI Pro, Ultra, or an eligible work plan on Antigravity Web.
5. Let students choose whether to toggle it **On** now or click **Run Now** later from home.

---

## Bonus Demo: Layering Meeting Prep Next (2:30–2:50)

Show how fast their desk grows once the foundation is in place. Open [`../starter-kit/skills/meeting-prep/SKILL.md`](../starter-kit/skills/meeting-prep/SKILL.md) and explain:
- One more SOP binder cross-references **today's Calendar** + **recent Gmail threads** + **Drive docs** → one-page prep brief before calls.
- Remind them of the **Decision Ladder**: *Prompt → Rule → Skill → Plugin/MCP → Automation*.

---

## Graduation Checklist (2:50–3:00)

Celebrate what every participant leaves with today:
- [ ] A calm `my-command-desk/` workspace in Knowledge Work layout
- [ ] A custom `GEMINI.md` handbook with voice, VIPs, grounding, and draft-only rules
- [ ] Live Gmail/Calendar connections (or local fallback tested)
- [ ] At least one reusable `SKILL.md` (`inbox-triage`)
- [ ] A tested weekday Morning Brief `/automation` with scoped permissions
- [ ] Confidence knowing what **not** to automate (keep humans clicking Send!)

**Suggested Take-Home Links:** Share `guides/01-mental-models.md` through `guides/07-models-thinking-levels-and-monitoring.md` for self-paced review.
