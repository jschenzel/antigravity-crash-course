# Session 1: From Chat Box to Personal Operations Desk

**Modules Covered:** Module 1 (Core Mental Models & Knowledge Work UI) + Module 2 (Drafting, Review & `GEMINI.md` Rules)  
**Total Duration:** ~3 hours (or two 90-minute weeks)  
**Instructor Prep:** Have a demo folder `demo-command-desk/` with 3–4 sample files (notes, a mock client email thread, a PDF) ready to project on screen.

---

## Run-of-Show Timeline

| Time | Block | Type | Goal |
| --- | --- | --- | --- |
| **0:00–0:15** | Welcome & "What's Broken About Chat?" | Group discussion | Surface the copy-paste pain everyone already feels |
| **0:15–0:40** | The Agent Loop + Clean Desk Mental Model | Short talk + live demo | Show *one* real task moving from folder → plan → Artifact |
| **0:40–1:05** | Lab 1: Setting Up Your Calm Command Desk | Hands-on | Everyone opens `my-command-desk/` in Knowledge Work layout |
| **1:05–1:25** | The Artifact + Inline Comment Loop | Live demo + hands-on | Draft a brief in an Artifact and edit with margin comments |
| **1:25–1:40** | **Break** | — | Walk around, rescue any stuck laptops |
| **1:40–2:00** | Why You Keep Repeating Yourself → `GEMINI.md` Rules | Mini-lesson | Explain Rules ("Employee Handbook") + 3 Grounding Rules |
| **2:00–2:40** | Lab 2: Write Your Personal `GEMINI.md` + Peer Check | Hands-on | Customize `GEMINI.md.template`, test it, refine with `/learn` |
| **2:40–3:00** | Show-and-Tell + Next-Week Habit | Wrap-up | 2–3 students share one rule they added |

---

## Live Demo Script (0:15–0:40)

### Beat 1: Contrast (3 min)
Ask the room: *"Raise your hand if you've ever pasted an email into ChatGPT, read the reply, edited it, pasted it back, and then had to explain your tone all over again next Tuesday."* (Almost every hand goes up.)

### Beat 2: The 5-Step Agent Loop (5 min)
Draw 5 boxes on the whiteboard: **Look → Plan → Act → Check → Hand Off**.
- Remind them: *"We're not learning coding today. We're learning how to manage a sharp assistant sitting at a desk."*

### Beat 3: Watch It Work Live (12 min)
1. Open your `demo-command-desk/` project in **Knowledge Work** layout so they see how calm and uncluttered it looks.
2. Point to `sources/` using **`@`** (don't paste the file contents).
3. Run a **concrete 4-part prompt** (Goal + Scope + Constraints + Verification):
   ```text
   Read everything inside @sources/ and create a one-page summary brief as an Artifact.
   - Cite the filename for every date, price, or action item.
   - If a detail is missing, write "Not specified in sources" instead of guessing.
   - Do not modify anything inside sources/.
   ```
4. **Highlight two things on screen:**
   - The draft opened in a clean **Artifact** pane beside the chat—originals untouched.
   - It flagged missing info instead of inventing fake numbers.

---

## Lab 1: Setting Up Your Calm Command Desk (0:40–1:05)

Walk around the room while students complete:
1. Open **Antigravity App**.
2. *(Personal accounts)* **Settings → General → Interface Layout → Knowledge Work**.
3. Open **New Project → Add Folder** and choose `my-command-desk/`.
4. Drop 2–3 real (non-confidential) files or the class sample packet into `sources/`.
5. Type the 4-part prompt above (or use **`/plan`** first to preview what it intends to do).

**Checkpoint Question:** *"Ask yourself: did your original files change at all?"* (Answer: No!)

---

## Mini-Demo & Lab 1B: Inline Comments (1:05–1:25)

Show how to stop rewriting full prompts:
1. Highlight one sentence in the Artifact → click **Comment** → type *"Make this punchier—two bullets max."* → **Add Comment**.
2. Highlight a second spot → click **Comment** → type *"Pull out the open questions into a checklist at the bottom."*
3. Type just three words in chat: **`Apply my comments`**.

Have every student leave at least **two inline comments** on their own Artifact and run `Apply my comments`. Mention **`/btw`** for quick side questions without cluttering their chat!

---

## Mini-Lesson: `GEMINI.md` — Your Employee Handbook (1:40–2:00)

Explain the **3 Grounding Rules** every desk needs:
1. **Cite your sources** (filename, email subject, or Doc title).
2. **Never invent missing details** (*"Not specified in sources"* beats a confident guess).
3. **Protect originals & drafts** (`sources/` is read-only; emails are **drafts only**).

Briefly introduce **layering**:
- *Global rules* = habits that follow you everywhere.
- *Folder rules (`GEMINI.md`)* = habits for this specific desk (personal vs. business).
- *Slash command `/learn`* = easy way to save a new preference without editing files manually.

---

## Lab 2: Build Your `GEMINI.md` (2:00–2:40)

1. Hand out or share [`../starter-kit/GEMINI.md.template`](../starter-kit/GEMINI.md.template).
2. Have students copy it into `my-command-desk/GEMINI.md` (or ask Antigravity in chat to create `GEMINI.md` from their answers!).
3. Spend 15 minutes customizing 4 spots:
   - **Voice & tone** (e.g., warm & brief, no corporate buzzwords)
   - **VIP contacts / domains** (who always floats to the top)
   - **Personal vs. business categories**
   - **Hard guardrails** (strict draft-only policy, source grounding)
4. **Peer Check (5 min):** Swap laptops or read aloud to a neighbor: *"Could a brand-new assistant follow these rules on Day 1 without asking you five questions?"*
5. **Quick Test (10 min):** Start a **New Conversation** inside `my-command-desk/` and ask: *"Summarize the standing rules you're following for this workspace."* Watch the room light up when it already knows their voice and guardrails with zero repeating!
6. **Bonus — Try `/learn`:** Ask students to tweak one preference in chat and run `/learn` to watch Antigravity propose updating their rules cleanly.

---

## Wrap-Up (2:40–3:00)
- **Recap:** *"Today you built the desk (Knowledge Work), the red-pen review loop (Artifacts + Comments), and the handbook (`GEMINI.md`). Next session we add the SOP binders (Skills), live Gmail/Calendar connectors, and a standing morning appointment (`/automation`)."*
- **Homework (optional, 10 min):** Try `/grill-me` on one real upcoming project or decision before next session.
