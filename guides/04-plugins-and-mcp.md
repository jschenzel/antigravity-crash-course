# 04 — Plugins & MCP: Connecting Live Tools Safely

**Official sources:** [Plugins](https://antigravity.google/docs/plugins/) · [Model Context Protocol (MCP)](https://antigravity.google/docs/mcp/)  
**Core goal:** Understand how Antigravity talks to Gmail, Calendar, Drive, and third-party apps without leaking control.

---

## 1. What Is MCP in Plain English?

**Model Context Protocol (MCP)** is a standard "USB-C plug" for AI assistants.

Before MCP, connecting an AI to a new app required messy custom code for every tool. With MCP, apps publish a standardized connector (**MCP server**) that lists the exact actions the assistant can take—like *search emails*, *create a draft*, or *read calendar events*.

MCP gives Antigravity three practical superpowers:
- **Live context:** No more downloading attachments or copy-pasting threads into chat.
- **Real actions (with approval):** Create Gmail drafts, add Calendar blocks, publish to Google Docs or Notion.
- **Interactive panels (MCP Apps):** Some connectors include clickable screens right inside the Antigravity App.

### Behind-the-Scenes Efficiency: Lazy Loading
Even if you connect lots of tools, Antigravity keeps your chat fast and focused by **lazy-loading** MCP tool descriptions by default. Only a short list of tool names sits in memory until the assistant actually needs one—then it reads that specific tool's instructions on demand.

---

## 2. How Plugins Make MCP Effortless

Instead of editing technical JSON files, most users install **Plugins** from the **Marketplace**. A single plugin can bundle:
- Pre-configured **MCP servers** (the live app bridge)
- Companion **Skills** (instructions telling Antigravity how to use the app well)
- **Starter prompt chips** (one-click example tasks)
- Optional **Rules**, **custom subagents**, **lifecycle hooks**, or (for local plugins only) **sidecars**

### Installing Plugins in the Antigravity App
1. Open **Plugins** in the left sidebar (below **Automations**).
2. Browse the **Marketplace** tab (for example: *Google Workspace* plugins like **Gmail**, **Google Calendar**, **Google Drive**, **Google Docs**, **Google Sheets**, **Google Slides**; or partners like **Notion**, **Canva**, **Figma**, **Dropbox**, **Docusign**).
3. Click **`+`** to add a plugin—or open its card first to inspect its **Starter Prompts**, **Skills**, **MCP**, **Agents**, and **Rules** tabs.
4. Manage, enable, disable, or uninstall anytime under **Plugins → Installed**.

> **Cross-surface sync:** Plugins installed in the Antigravity App automatically stay synced and visible if you ever open the Antigravity CLI.

---

## 3. Sign-In, OAuth, and Accounts

Most Google Workspace and partner plugins use **OAuth 2.0**—the standard *"Sign in with Google / Authorize app"* browser window you already know. You never have to copy secret passwords into chat.

- **First use sign-in:** OAuth plugins install enabled and prompt you to sign in via your browser the first time a tool is called (or click **Sign in required** under **Plugins → Installed**).
- **Multiple accounts:** You can connect and switch between accounts (e.g., personal vs. business) via the plugin's account settings.
- **API keys (some third-party tools):** If a plugin requires a key or token, Antigravity prompts for it in a setup dialog when you toggle the plugin on.

> **Important Layout Note (Knowledge Work vs. Software Engineering):**  
> In the **Knowledge Work** layout, **Plugins → Installed** displays **Plugins only** and hides the standalone **MCP Servers** section (though already-configured servers keep running in the background). Official Marketplace plugins (like Gmail and Drive) always manage their sign-in inside **Plugins → Installed**, *not* in `mcp_config.json`. If you ever need to add a custom remote MCP server later, temporarily switch **Settings → General → Interface Layout** to **Software Engineering** (or use `/mcp` in the CLI).

---

## 4. Permissions & Safe Tool Approval Habits

Every MCP tool runs through Antigravity's permission system:
- **Default is Ask mode:** Unconfigured actions pause for your approval before executing.
- **On personal Google Accounts:** Read-only Google Workspace lookups typically run smoothly, while write/change actions (creating a draft, editing a doc, deleting, sending) ask separately or obey your explicit rules.
- **Scoped rules:** Under the hood, permissions can target one exact tool (`mcp(server/tool)`) rather than granting blanket access to an entire app (`mcp(server/*)`).

### Practical Safety Checklist for Students & Teams
1. **Only install plugins you actually need.** Fewer connected apps = smaller surface area and cleaner context.
2. **Start with Read + Draft habits.** For email, build a firm rule: *read messages and create Gmail drafts only; never send or delete*.
3. **Read the approval card before clicking Allow.** Check *which* account, *which* file/recipient, and *whether* the action reads vs. writes.
4. **Check status if a connection stalls.** Go to **Plugins → Installed** to reconnect an expired sign-in. If workplace IT policies block a Workspace plugin, export files as PDFs/CSVs and drop them into a local project folder instead.

---

## 5. Crash Course: What You Can Actually Do With Plugins Today

If you want to feel the power of Plugins in your first afternoon, install just **2–3 from the Marketplace** and try one real prompt per app:

| Plugin | Everyday Life / Business Recipe | Safe Habit |
| --- | --- | --- |
| **Gmail** | *"Summarize unread emails from the last 24 hours by priority and stage draft replies for top items."* | Draft-only rule—never auto-send |
| **Google Calendar** | *"Check my week for back-to-back overload, missing meeting links, and open 90-minute focus blocks."* | Read-only first; approve any new holds |
| **Google Drive** | *"Search `@drive:` for everything related to [Client/Project] and summarize open decisions with links."* | Cite every Drive doc title |
| **Google Docs** | *"Read this shared Doc plus its open comments, and draft a cleaner version in an Artifact or a new tab."* | Don't overwrite commented live text |
| **Google Sheets** | *"Inspect this tracker and show me a preview table of proposed updates before touching a single row."* | Always review the diff preview |
| **Google Slides** | *"Outline a 6-slide client workshop deck from my notes before generating anything."* | Approve structure first |
| **Notion** | *"Turn my local workshop outline Artifact into a clean team page inside Notion."* | Great for client/student hubs |
| **Canva** | *"Review, resize, or check brand consistency across existing campaign assets."* | Verify final visuals before publishing |
| **Dropbox / Docusign** | *"Locate recent files or check document status from one chat without tab-hopping."* | Read-only lookup before any action |

> **Pro tip for learning fast:** Open any card inside **Plugins → Marketplace** and read its **Starter Prompts** chips at the top—they show the exact sweet spot each plugin was built for.

---

## 6. Installing Custom or Shared Plugins (For Later)
When you're ready to package your own course kit or business ops bundle:
- **Project-only plugin:** Put its folder in `.agents/plugins/` inside that workspace. *(Note: Local workspace plugins cannot run background sidecars.)*
- **Global plugin (all workspaces on your computer):** Put its folder in `~/.gemini/config/plugins/`.
- If a plugin declares background sidecar permissions or required setup inputs, Antigravity automatically holds it **Disabled** until you walk through the **Review permissions** dialog.

---

## Go Deeper: Official Docs & Outside Resources

- **[Plugins Docs](https://antigravity.google/docs/plugins/)** — Everything a plugin bundles, managing plugins across App/Mobile/CLI/IDE, and local installation paths.
- **[Antigravity Marketplace](https://antigravity.google/docs/marketplace/)** — Browse official Google Workspace, Build with Google, and partner plugins (Notion, Canva, Figma, Dropbox, Docusign, etc.).
- **[Model Context Protocol (MCP) Docs](https://antigravity.google/docs/mcp/)** — OAuth sign-in, permissions (`mcp(server/tool)`), lazy vs. eager tool loading, and custom server config.
- **[MCP Apps (Interactive Panels)](https://antigravity.google/docs/mcp-apps/)** — How connectors can render clickable visual panels right inside the Antigravity App.
- **[Build Plugins](https://antigravity.google/docs/build-plugins/)** — Package your own Rules, Skills, and MCP tools into a shareable plugin for your team or students.
- **[Build MCP Servers](https://antigravity.google/docs/build-mcp-servers/)** — Technical reference for creating custom local or remote MCP connectors.
- **[Build with Google](https://antigravity.google/docs/build-with-google/)** — Curated Google ecosystem plugin bundles.
- **[Model Context Protocol Official Site](https://modelcontextprotocol.io)** *(outside resource)* — The open industry standard behind MCP across AI tools.
