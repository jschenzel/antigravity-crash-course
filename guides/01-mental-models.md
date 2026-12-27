# 01 — Core Mental Models: From Chatting to Directing an Agent

**Official source:** [Learn with Antigravity](https://antigravity.google/docs/learn/) (`how-agents-work`, `prompting`, `context-and-tokens`, `verification-and-guardrails`)  
**Audience:** Non-technical professionals, founders, operators, and course learners

---

## 1. The Big Shift: Standard Chat vs. The Agent Loop

A standard chat app is like **texting a smart friend**: you ask a question, it guesses an answer from memory in one reply, and you do all the copying, pasting, checking, and filing.

**Google Antigravity** runs an **agent loop**—more like **working with a capable executive assistant** who can open your folders, check your calendar, draft a document, spot a missing number, fix it, and hand you the finished draft to approve.

Every task moves through five simple steps:

1. **Inspect context:** Reads the relevant files, emails, notes, and your standing rules.
2. **Plan the next step:** Decides what to check or draft first.
3. **Use a tool:** Opens a file, searches Drive, reads a Gmail thread, or saves a draft.
4. **Check the result:** Reads what actually came back (instead of guessing).
5. **Refine and hand off:** Fixes gaps, repeats if needed, and summarizes what's ready for your review.

> **Plain-English Rule of Thumb:** Don't ask Antigravity *what to write* so you can paste it around. Give it the goal, point it to the real files, and let it assemble and verify the draft for you.

### Picking the Right "Team Size" (Agent Patterns)
Most everyday life and business work only needs **one conversation** (Single Agent). As a rule, start simple:

- **Single Agent (default):** Great for inbox triage, drafting a memo, organizing notes, or summarizing a meeting.
- **Subagents:** Built-in helpers Antigravity dispatches quietly in the background (for deep research or web browser tasks) so your main thread stays clean.
- **Orchestrator** *(paid plans)*: Pairs a careful planner model with a faster executor model inside one chat.
- **Swarm (`/swarm`) / Boost (`/boost`) / Teamwork (`/teamwork`):** Save these for big, multi-part projects—for example, auditing a whole folder of contracts, docs, and spreadsheets at once with a separate verifier checking everyone's work.

---

## 2. How to Give Clear Instructions (Without Becoming a Prompt Engineer)

You don't need magic phrasing. Strong instructions answer **four plain questions**:

| Part | What It Tells the Assistant | Business Example |
| --- | --- | --- |
| **Goal** | The exact finished outcome | "Create a one-page prep brief for my 2 PM client call." |
| **Scope & Inputs** | Which real sources to read | "Check today's Calendar invite, recent Gmail threads with Sarah, and `clients/acme-notes.md`." |
| **Constraints** | Boundaries and style rules | "Keep it under 1 page. Do not edit my original notes. Draft replies only—never send." |
| **Verification** | How to prove it's accurate | "Cite the email subject or filename for every date, price, or commitment. Flag anything missing as *Not specified*." |

### Vague vs. Concrete

- **Vague:** *"Help me prep for my meetings today."* (Forces the AI to guess which meetings, what tone, and how much detail.)
- **Concrete:** *"Review today's Google Calendar events, match each with the last 2 weeks of Gmail threads from those attendees, and write a one-page prep brief as an artifact with open questions and source subjects."*

### Layer Your Instructions (Stop Repeating Yourself)
Instead of re-typing your preferences every morning, put each instruction at the right layer:

- **Global Rules** (`~/.gemini/GEMINI.md` or `~/.gemini/config/GEMINI.md`): Personal habits that apply everywhere (your tone, formatting style, never send emails automatically).
- **Project Rules** (`GEMINI.md`, `AGENTS.md`, or `.agents/rules/*.md` in a folder): Rules for one area of your life or business (client VIP list, how to tag leads vs. personal mail).
- **Skills** (`SKILL.md`): Step-by-step SOP binders that stay tucked away until you need them (or call them with `/<skill-name>`).
- **This Chat's Prompt**: Only what's unique to *right now*.

> **Shortcut:** Whenever you correct Antigravity twice on the same preference, type **`/learn`**. It proposes saving that lesson as a reusable Rule or Skill so you never repeat yourself again.

---

## 3. Context Hygiene: Treat Memory Like a Clean Desk

Models read text in chunks called **tokens** (roughly 1 token ≈ ¾ of an English word). Every conversation shares one desk—the **context window**—holding your instructions, files read so far, email threads, and the conversation history.

Even with a large desk, **piling everything on it backfires**:
- **Diluted focus:** Old tangents and unrelated files bury the lines that actually matter.
- **Slower & costlier turns:** Bigger threads take longer and burn through your quota faster.
- **Stale assumptions:** Half-finished ideas from an hour ago can sneak into a new draft.

### How to Keep Your Desk Clean
Antigravity already helps behind the scenes: external tool schemas (MCP) are **lazy-loaded** on demand, and always-on rules share a **20,000-token budget** (demoting oversized files to on-demand pointers automatically). Add these four habits:

1. **Reference, don't paste:** Use **`@`** to point to a file or folder path (or **`@drive:`** for Drive files) so Antigravity reads only what it needs.
2. **Use Quote for precision:** Highlight one line or paragraph and click **Quote** (`Cmd+L` / `Ctrl+L`) instead of pasting a whole page back in.
3. **Use `/btw` for side quests:** Need to check a quick date or number without derailing your main thread? Run **`/btw <question>`**—it answers in a read-only side tab and keeps your main chat spotless.
4. **Reset or summarize between phases:**
   - Long thread turning fuzzy? Run **`/compact <focus>`** to boil earlier turns into a clean checkpoint.
   - Wrong turn? Click **Revert** (in the App) to undo a dead end.
   - Switching topics? Start a **New Conversation**.

---

## 4. Verification and Guardrails: Trust, But Verify

An AI assistant can write a very confident, well-formatted brief that still contains a wrong date or an outdated price. **Verification isn't a bonus step—it's part of every workflow.**

### Three Habits That Stop Hallucinations
1. **Ground every claim in a primary source:** Ask for citations (filename, email subject, Doc title, or date). If a detail isn't in the sources, require the agent to write *"Not specified in sources"* instead of guessing.
2. **Separate drafts from originals:** Always review long outputs in an **Artifact** (a side-panel document) or a new versioned file—never let an agent overwrite your raw source folder or live shared doc without review.
3. **Check numbers and edge cases yourself:** For budgets, contracts, or outgoing client messages, skim the cited source directly before clicking send.

### Built-In Safety Layers
- **Permissions (`Deny > Ask > Allow`):** You control what Antigravity can read, write, browse, or call in connected apps. Explicit **Deny** rules always beat **Ask** or **Allow**.
- **Plan first with `/plan`:** For big tasks, ask Antigravity to write a step-by-step plan and pause for your approval before touching anything.
- **Clarify first with `/grill-me`:** If your idea is still fuzzy, `/grill-me` interviews you one question at a time before drafting.

---

## Quick Teaching Takeaway
If a student remembers only one sentence from this guide, make it this:

> **"Stop treating AI like a vending machine you talk to once. Treat it like an assistant sitting at a clean desk with your folder open, your playbook on the shelf, and a red pen waiting for your approval."**

---

## Go Deeper: Official Docs & Outside Resources

- **[Learn with Antigravity](https://antigravity.google/docs/learn/)** — Full hub for AI foundations, decision guides, and Knowledge Work walkthroughs.
- **[How AI Agents Work](https://antigravity.google/docs/learn/how-agents-work/)** — Deeper look at the agent loop, tools, hooks, and staying in control.
- **[Prompting and Instructions](https://antigravity.google/docs/learn/prompting/)** — Layering instructions, negative constraints, and fixing common prompt failure modes.
- **[Context Windows and Tokens](https://antigravity.google/docs/learn/context-and-tokens/)** — Why stuffing chat backfires and how to keep long sessions sharp with `@`, Quote, `/btw`, and `/compact`.
- **[Verification and Guardrails](https://antigravity.google/docs/learn/verification-and-guardrails/)** — Catching hallucinations and layering permissions, sandboxing, and human review.
- **[Choosing an Agent Pattern](https://antigravity.google/docs/learn/choosing-an-agent-pattern/)** — When one chat is enough vs. Orchestrator, subagents, `/swarm`, or `/run-workflow`.
- **[Gemini API: Prompt Design Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)** *(outside resource)* — Broader Google documentation on structuring clear prompts across Gemini models.
- **[Gemini API: Understand and Count Tokens](https://ai.google.dev/gemini-api/docs/tokens)** *(outside resource)* — Practical explanation of how text gets split into tokens behind the scenes.
