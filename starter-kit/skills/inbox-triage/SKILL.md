---
name: inbox-triage
description: Triage unread Gmail messages into priority buckets (Urgent/VIP, Business Leads, Action Needed, Newsletters/FYI), write a concise Daily Brief citing exact email subjects, and stage draft-only Gmail replies without ever sending, deleting, or archiving mail. Use when asked to triage inbox, prep a morning email digest, or draft replies for unread mail.
---

# Inbox Triage (Draft-Only SOP)

Follow this procedure carefully to turn unread email into a calm Daily Brief plus ready-to-review Gmail drafts.

## Hard Safety Guardrails

- **DRAFT-ONLY:** Never send, forward, delete, or archive any email. Only read messages and create **Gmail drafts**.
- **GROUNDING:** Cite the sender and exact email subject for every item listed. Never invent dates, prices, or commitments; write `Not specified in sources` if missing.
- **RESPECT `GEMINI.md`:** Apply the workspace's writing voice, VIP contacts, and personal-vs-business rules.

## Steps

1. **Gather unread messages:**
   - Default window: unread Gmail messages from the **last 24 hours** (or the window the user specifies, such as "since Friday" or "last 48 hours").
   - Ignore spam/trash. Note the exact time window covered at the top of the brief.

2. **Categorize every message into one of four buckets:**
   - **1. Urgent / VIP:** Time-sensitive requests, active clients, or anyone listed under VIPs in `GEMINI.md`.
   - **2. Business Leads & Inquiries:** New prospects, referrals, booking/workshop questions, or partnership outreach.
   - **3. Action Needed (Non-Urgent):** Invoices, scheduling checks, admin tasks, or personal replies that can wait until later today.
   - **4. Newsletters / FYI:** Digests, receipts, automated notifications, and cold sales outreach (summarize tightly in 1 short bullet each; do **not** draft replies).

3. **Stage Gmail Drafts (Buckets 1 & 2 only, unless asked otherwise):**
   - Create a concise **Gmail draft reply** in the thread matching the voice and sign-off in `GEMINI.md`.
   - If an email asks a question whose answer is not in the thread or workspace files (e.g., exact fee or open date), insert a clear `[Fill in: ...]` placeholder instead of guessing.
   - Do **not** create drafts for newsletters, receipts, automated alerts, or obvious cold pitches.

4. **Produce the Daily Brief:**
   - In an interactive chat: open the brief as an **Artifact**.
   - During a scheduled `/automation` run: save the brief to `briefs/YYYY-MM-DD-inbox-triage.md` (and include a concise summary in the run reply).
   - Use this structure:

```markdown
# Morning Inbox Brief — [YYYY-MM-DD]
**Window covered:** [e.g., Unread from the last 24 hours] | **Messages reviewed:** [count] | **Drafts staged:** [count]

## TL;DR (Top 3 Things Right Now)
- [Item 1 — sender + subject + action]
- [Item 2 — sender + subject + action]
- [Item 3 — sender + subject + action]

## 1. Urgent / VIP
- **[Sender]** — *"[Exact Subject]"*  
  - Summary: [1–2 lines grounded in the email]
  - Draft staged: Yes / No (`[note any placeholder to fill in]`)
  - Suggested next step: [action]

## 2. Business Leads & Inquiries
- ...

## 3. Action Needed (Non-Urgent)
- ...

## 4. Newsletters / FYI
- [Compact 1-line bullets grouped cleanly]

## Open Placeholders / Missing Info
- [List any `[Fill in: ...]` items or `Not specified in sources` flags to verify before clicking Send]
```

5. **Final safety confirmation:**
   - Explicitly end with one short line confirming: *"No emails were sent, deleted, or archived. Review all staged drafts in Gmail before sending."*
