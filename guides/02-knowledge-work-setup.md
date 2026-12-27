# 02 — Setting Up the Knowledge Work Workspace

**Official source:** [Getting started with Knowledge Work](https://antigravity.google/docs/learn/knowledge-work/)  
**Surface:** Desktop Antigravity App

---

## 1. Same Powerful Assistant, Calmer Screen

You don't need to stare at code diffs, terminals, or developer menus to use Antigravity for emails, research, planning, and small-business operations.

On **personal Google Accounts** (Free, Google AI Plus, Google AI Pro, and Google AI Ultra), Antigravity includes a **Knowledge Work** layout that hides developer panels while keeping the exact same assistant, privacy controls, saved rules, and connected apps.

### How to Turn It On
- **During first launch:** Pick **Knowledge Work** (or Science, Design, or Other) when asked what best describes your work. This opens the calmer layout and adds starter prompt chips above the Home box for Google Calendar, Drive, and Slides.
- **Already signed in?** Open **Settings** (bottom of the left sidebar, or `Cmd+,` / `Ctrl+,`) → **General** → **Interface Layout** → **Knowledge Work**. It switches immediately with no restart required.

> **Business & Enterprise Account Note:** Google Workspace business and Gemini Enterprise accounts always use the **Software Engineering** layout, so the *Interface Layout* option won't appear in Settings. Every single workflow in this guide still works identically—the side panel simply labels your files **Workspace** instead of **Folders**.

### What Changes in Knowledge Work Layout
| Area | What You See |
| --- | --- |
| **Projects & Sidebar** | Clean local folders without code-tracking menus or editor handoff buttons. |
| **Conversation Thread** | Shows a short live progress line while working, then clears it. Approval cards use plain-language summaries. |
| **Side Panel (Overview)** | Stays hidden until needed, then organizes outputs into **Documents**, **Artifacts**, **Links**, **Uploads**, and **Background Tasks**. |
| **Settings & Plugins** | Keeps the focus on installed **Plugins** while Rules run quietly in the background. Developer tools stay tucked under **Advanced Settings**. |

---

## 2. Bringing In Your Files and Apps

Antigravity works dramatically better when reading your real documents rather than short summaries pasted into chat.

### Option A: No Project vs. Folder Project
- **No Project:** Best for quick one-off questions, brainstorming, or dropping in a couple of small attachments.
- **Folder Project (Recommended for business & course work):** A project is just a regular folder (or set of folders) on your computer with its own saved chats, rules, and permissions. Create one from the project menu at the bottom of the Home message box: **New Project → Add Folder → Create**.

> **Tip for big packets:** Chat attachments have size/count limits (for example, ZIP files over 20 MB). Unzip folders onto your computer and open them as a **Folder Project** instead. On Windows, use a short folder path like `Documents\CommandDesk`.

### Option B: PDFs, Spreadsheets, and Notes
- Drag and drop files into the message box, click **Add Context (`+`)**, or type **`@`** to pick files inside your project folder.
- **PDFs** open in a built-in viewer in the side panel—you can search, highlight a passage, and click **Comment** or **Quote**.
- Keep original files untouched by asking for outputs as an **Artifact** or a new versioned filename.

### Option C: Connecting Google Workspace & Partner Tools
1. Click **Plugins** in the left sidebar (labeled *Customizations* in older 2.x versions) and open **Marketplace**.
2. Add the official Google Workspace plugins you need—**Gmail**, **Google Calendar**, **Google Drive**, **Google Docs**, **Google Sheets**, and **Google Slides**—plus partner apps like **Notion**, **Canva**, **Figma**, **Dropbox**, or **Docusign**.
3. Each Google app signs in separately in your browser the first time you use it. Check status anytime under **Plugins → Installed**.
4. Once **Google Drive** is connected, use **Add Context (`+`) → Drive**, type **`@drive:`**, or paste a Docs/Sheets/Slides link straight into chat.

---

## 3. Your Everyday Draft & Review Loop

Stop scrolling through a long chat window to edit a memo or brief. Treat Antigravity like a teammate sharing a draft document beside your conversation:

1. **Ask for an outline + Artifact first:** For bigger jobs, say *"Read these files, list key assumptions and missing info, and put the draft in an Artifact."* That way you catch misunderstandings in seconds and protect your original files.
2. **Use inline comments instead of rewriting prompts:**
   - Highlight any sentence, heading, or table row in a text artifact (or PDF).
   - Click **Comment**, write your note, and click **Add Comment**.
   - Drop as many comments as you want across the draft.
   - Send one short message: **`Apply my comments`**. Antigravity updates every flagged spot in one pass.
3. **Know when to stop a drifting run:** Click the red square **Cancel** button in the message box to pause and redirect in smaller steps. Your saved draft stays safe under **Overview → Artifacts**.

---

## 4. Approvals & Protecting Originals

By default, Antigravity starts in **Request Review** mode (adjustable in **Settings → Permissions → Permission preset** or the picker next to the message box):
- It can read and edit files **inside your open project folder** automatically.
- It pauses with a plain-language approval card before touching files **outside** that folder, running sensitive commands, or creating/editing/sending/deleting in connected apps.
- On personal Google Accounts, read-only Google Workspace lookups run automatically, while write actions ask first.

> **Always check unfamiliar approval cards.** If a prompt asks to read a sensitive config/password file or perform an action you didn't expect, decline it and ask Antigravity to explain what it needs first.

---

## 5. High-Leverage Slash Commands for Non-Coders

Type `/` in the message box anytime to browse commands—no memorization needed:

| Command | Plain-English Use | When to Reach for It |
| --- | --- | --- |
| **`/learn`** | Saves a rule or repeatable workflow after you approve its draft proposal. | "Save that I always want briefs as Artifacts and drafts never sent." |
| **`/plan`** | Reads your files without editing and presents a step-by-step plan to approve. | Before reorganizing folders or assembling a big multi-file brief. |
| **`/grill-me`** | Interviews you one question at a time to fill in missing decisions before drafting. | When you have a fuzzy idea for a launch plan, proposal, or workshop. |
| **`/plan /grill-me`** | Combines both: interviews you first, then writes the plan for approval. | Major projects or new client engagements. |
| **`/btw`** | Opens a quick read-only side question without interrupting or cluttering chat. | Checking a number, date, or file while a long draft runs. |
| **`/schedule`** | Sets an in-chat timer or reminder while this conversation stays open. | Same-day check-ins or afternoon follow-up nudges. |
| **`/automation`** | Creates a recurring background task managed in the **Automations** tab. | Morning inbox triage or weekly calendar prep. |
| **`/antigravity-guide`** | Answers questions directly from official Antigravity docs. | Whenever you wonder where a setting lives. |

---

## 6. Sharing Finished Work Safely

Antigravity chats stay private—there's no public "share this chat" link. Hand finished work off where your team or clients already live:

- **Google Docs:** Ask Antigravity in chat to create a new Google Doc from your draft. (There's no one-click button in the artifact menu; asking in chat converts headings, lists, links, and tables cleanly.)
- **PDF / Local copy (no plugins needed):** Click **More actions (`⋮`)** at the top right of the artifact → **Export as PDF**, **Export Artifact**, or **Copy**.
- **Gmail Drafts:** Ask Antigravity to save a summary or reply as a **Gmail draft**. Drafts never send automatically—even from scheduled automations.
- **Notion:** Ask to publish directly to a Notion page (with the Notion plugin connected).

### Four Safety Habits for Shared Google Docs
Because the Google Docs plugin writes directly to the live file (not Suggesting mode):
1. Read the Doc **and its open comments** first before proposing changes.
2. Draft bigger revisions privately in a **local Artifact** first.
3. For major rewrites, ask Antigravity to put the proposed version in a **new tab** inside the same Google Doc.
4. Limit direct edits to comment-free sections—where people are debating text, ask Antigravity to **add or reply to a comment** instead.

---

## Go Deeper: Official Docs & Outside Resources

- **[Getting Started with Knowledge Work](https://antigravity.google/docs/learn/knowledge-work/)** — Full official Day-1 setup guide with screenshots for the Knowledge Work layout.
- **[Hands-On: Draft a Launch Brief from Messy Files](https://antigravity.google/docs/learn/draft-a-launch-brief/)** — Official 10–15 minute guided exercise practicing Artifacts, inline comments, and exports.
- **[Hands-On: Build an Interactive Quarterly Review Hub](https://antigravity.google/docs/learn/build-interactive-quarterly-review/)** — Connect Google Drive, Sheets, and Gmail plugins to synthesize scattered files into a visual review hub.
- **[Artifacts](https://antigravity.google/docs/artifacts/)** — How reviewable side-panel drafts, comments, and exports work.
- **[Mentions and Quoting (`@` and Quote)](https://antigravity.google/docs/at-mentions/)** — Shortcuts for pointing to local files, Drive files, and exact highlighted lines.
- **[Projects](https://antigravity.google/docs/projects/)** — Organizing related local folders, chats, and permissions into dedicated desks.
- **[Slash Commands Overview](https://antigravity.google/docs/slash-commands/)** — Browsable directory of every built-in shortcut.
- **[`/learn` Command](https://antigravity.google/docs/commands/learn/)** — Capturing corrections and repeatable habits into persistent Rules or Skills.
- **[`/plan` Command](https://antigravity.google/docs/plan/)** — Reviewing a written step-by-step plan before Antigravity edits anything.
- **[`/grill-me` Command](https://antigravity.google/docs/commands/grill-me/)** — Interactive question-by-question interview to sharpen fuzzy briefs.
