---
name: meeting-prep
description: Cross-reference today's Google Calendar events with recent Gmail threads and relevant Google Drive or local workspace files to build a concise one-page Meeting Prep Brief before calls. Use when asked to prep for today's meetings, build a morning calendar brief, or gather context on upcoming attendees.
---

# Meeting Prep Brief (Read-Only SOP)

Build a calm, grounded, one-page prep brief so the user walks into every call knowing the last touchpoint, open commitments, and sharpest questions to ask.

## Hard Safety Guardrails

- **READ-ONLY:** Do not modify, move, cancel, or create Calendar events, and do not send any emails.
- **GROUNDING:** Cite the exact Calendar event title, Gmail subject, or Drive/local filename for every fact, date, or promise.
- **NO GUESSING:** If agenda items, goals, or past context are missing, write `Not specified in sources` rather than inventing details. Prefix interpretations with `[Inference]`.

## Steps

1. **Pull Calendar events:**
   - Read Google Calendar events for **today** (or the date range the user specifies).
   - Note local timezone, start/end time, title, location/meet link (if present), description, and attendee names/emails.
   - Flag any **back-to-back conflicts** or missing video links.

2. **Gather recent context for each non-trivial meeting** *(skip solo reminders or lunch blocks unless requested)*:
   - Search **Gmail** for recent threads (last 14–30 days) with each attendee or matching the meeting title/project keyword.
   - If **Google Drive** is connected (or local files exist in `sources/`), check for matching notes, proposals, or agendas.

3. **Distill a crisp Prep Card per meeting:**
   - **Time / Title / Attendees**
   - **Last Touchpoint:** 1–2 sentences summarizing the most recent email or doc (with exact subject/filename).
   - **Open Commitments / Pending Questions:** Promises made by either side, unanswered questions, or deliverables due.
   - **2–3 Sharp Questions / Decisions for This Call:** Prefix any suggested talking points with `[Inference]` if they aren't verbatim in the agenda.
   - **Gaps / Missing Context:** Anything important marked `Not specified in sources`.

4. **Output the Meeting Prep Brief:**
   - In an interactive chat: open the brief as an **Artifact**.
   - During a scheduled `/automation` run: save to `briefs/YYYY-MM-DD-meeting-prep.md` (and summarize in the run reply).
   - Use this structure:

```markdown
# Meeting Prep Brief — [YYYY-MM-DD]
**Meetings covered:** [count] | **Calendar alerts:** [conflicts / missing links or "None"]

## Quick Schedule Snapshot
| Time | Meeting | Attendees | Context Found |
| --- | --- | --- | --- |
| 9:00 AM | [Title] | [Names] | [Gmail / Drive / None found] |

## Meeting Cards

### 1. [Start–End Time] — [Meeting Title]
- **Attendees:** [Names & emails]
- **Link / Location:** [Meet link, room, or `Not specified in sources`]
- **Last Touchpoint:** [Summary + exact email subject or doc title]
- **Open Commitments & Pending Items:**
  - [Item + source citation]
- **Suggested Questions / Decisions:**
  - `[Inference]` [Question 1]
  - `[Inference]` [Question 2]
- **Gaps:** [Missing agenda/docs or "None"]
```

5. **Final safety confirmation:**
   - Close with one line confirming no Calendar events or emails were modified.
