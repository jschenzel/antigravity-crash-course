#!/usr/bin/env python3
"""Zero-dependency static site generator for the Antigravity Crash Course & Flipped-Classroom Site.

Reads Markdown from:
  - guides/*.md        (auto-discovered in sorted order)
  - course/*.md        (rendered inside admin/)
  - starter-kit/       (rendered with Copy & Download buttons in starter-kit/)

Outputs static HTML/CSS/JS to:
  - site/

All internal links are relative so the site works seamlessly over file://,
python3 -m http.server, GitHub Pages, Cloudflare Pages, or any subpath.
"""

from __future__ import annotations

import html
import json
import math
import os
import re
import shutil
from datetime import datetime
from pathlib import Path
from typing import Callable, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent
GUIDES_DIR = ROOT / "guides"
COURSE_DIR = ROOT / "course"
STARTER_DIR = ROOT / "starter-kit"
SITE_DIR = ROOT / "site"


# ---------------------------------------------------------------------------
# Curated verified official & outside resources (for /resources/ and /guides/)
# ---------------------------------------------------------------------------

RESOURCE_CATEGORIES: List[Tuple[str, str, List[Tuple[str, str, str, str]]]] = [
    (
        "Core Mental Models & Learning Hub",
        "Start here to shift from single-turn chatting to directing an agent loop.",
        [
            ("Learn with Antigravity", "https://antigravity.google/docs/learn/", "Official Docs", "Central hub for AI foundations, decision guides, and Knowledge Work walkthroughs."),
            ("How AI Agents Work", "https://antigravity.google/docs/learn/how-agents-work/", "Official Docs", "Explains the inspect → plan → act → check loop, hooks, and agent patterns."),
            ("Prompting and Instructions", "https://antigravity.google/docs/learn/prompting/", "Official Docs", "Four-part prompt structure, layering rules, and fixing common failure modes."),
            ("Context Windows and Tokens", "https://antigravity.google/docs/learn/context-and-tokens/", "Official Docs", "How to keep sessions focused using @-mentions, Quote, /btw, and /compact."),
            ("Verification and Guardrails", "https://antigravity.google/docs/learn/verification-and-guardrails/", "Official Docs", "Preventing hallucinations and layering human approvals, Deny rules, and sandboxing."),
            ("Choosing an Agent Pattern", "https://antigravity.google/docs/learn/choosing-an-agent-pattern/", "Official Docs", "When a single chat is enough vs. Orchestrator, subagents, /swarm, or workflows."),
            ("Gemini API: Prompt Design Strategies", "https://ai.google.dev/gemini-api/docs/prompting-strategies", "Outside Resource", "Broader Google guide to writing clear, reliable prompts across Gemini models."),
            ("Gemini API: Understand and Count Tokens", "https://ai.google.dev/gemini-api/docs/tokens", "Outside Resource", "How text gets split into tokens and why concise context saves time and quota."),
        ],
    ),
    (
        "Knowledge Work & Everyday Setup",
        "Use the calmer Knowledge Work workspace for email, research, docs, and daily operations.",
        [
            ("Getting Started with Knowledge Work", "https://antigravity.google/docs/learn/knowledge-work/", "Official Docs", "Day-1 guide to enabling Knowledge Work layout, Artifacts, inline comments, and sharing."),
            ("Draft a Launch Brief from Messy Files", "https://antigravity.google/docs/learn/draft-a-launch-brief/", "Official Lab", "10–15 minute guided exercise practicing Artifacts, comments, and PDF/Doc exports."),
            ("Build an Interactive Quarterly Review Hub", "https://antigravity.google/docs/learn/build-interactive-quarterly-review/", "Official Lab", "Connect Drive, Sheets, and Gmail plugins to build a clickable review hub."),
            ("Artifacts", "https://antigravity.google/docs/artifacts/", "Official Docs", "Reviewable side-panel drafts, inline comments, and export options."),
            ("Mentions and Quoting (@ and Quote)", "https://antigravity.google/docs/at-mentions/", "Official Docs", "Shortcuts for referencing files, folders, Drive docs, and exact passages."),
            ("Projects", "https://antigravity.google/docs/projects/", "Official Docs", "Organize related folders, chats, and permissions into dedicated desks."),
            ("Slash Commands Overview", "https://antigravity.google/docs/slash-commands/", "Official Docs", "Full browsable directory of built-in shortcuts."),
            ("/learn Command", "https://antigravity.google/docs/commands/learn/", "Official Docs", "Turn corrections and repeatable tasks into persistent Rules or Skills."),
            ("/plan Command", "https://antigravity.google/docs/plan/", "Official Docs", "Review a step-by-step plan before Antigravity edits anything."),
            ("/grill-me Command", "https://antigravity.google/docs/commands/grill-me/", "Official Docs", "Resolve missing decisions one question at a time before drafting."),
            ("Commands & Shortcuts Cheat Sheet", "https://antigravity.google/docs/cheatsheet/", "Official Docs", "One-page quick reference for commands, shortcuts, and customizations."),
        ],
    ),
    (
        "Rules, Skills, Hooks & Extensions",
        "Know which building block to reach for so you don't over-engineer simple tasks.",
        [
            ("Extending Antigravity", "https://antigravity.google/docs/learn/extending-antigravity/", "Official Docs", "Official decision guide comparing built-in tools, Skills, MCP, Sidecars, and Plugins."),
            ("Rules", "https://antigravity.google/docs/rules/", "Official Docs", "Always-on vs. conditional instructions using GEMINI.md, AGENTS.md, and .agents/rules/."),
            ("Skills", "https://antigravity.google/docs/skills/", "Official Docs", "On-demand SOP folders (SKILL.md) with progressive disclosure."),
            ("Hooks", "https://antigravity.google/docs/hooks/", "Official Docs", "Deterministic safety checks that run automatically before or after tool calls."),
            ("Subagents & Custom Agents", "https://antigravity.google/docs/subagents/", "Official Docs", "Focused helper roles with dedicated instructions and tool allowlists."),
            ("Customization Discovery", "https://antigravity.google/docs/customization-discovery/", "Official Docs", "Where Antigravity loads Rules, Skills, and Plugins—and how to troubleshoot."),
            ("Agent Skills Open Standard", "https://agentskills.io/home", "Outside Standard", "The open specification powering portable SKILL.md SOP binders."),
            ("Google Agent Skills on GitHub", "https://github.com/google/skills/tree/main/plugins/cloud/google-cloud-developer", "Outside Resource", "Real-world published SKILL.md packages you can browse for structure ideas."),
        ],
    ),
    (
        "Plugins & Model Context Protocol (MCP)",
        "Connect Gmail, Calendar, Drive, Docs, Sheets, Notion, Canva, and third-party apps safely.",
        [
            ("Plugins", "https://antigravity.google/docs/plugins/", "Official Docs", "What plugins bundle and how to manage them across App, Mobile, CLI, and IDE."),
            ("Antigravity Marketplace", "https://antigravity.google/docs/marketplace/", "Official Catalog", "Browse Google Workspace, Build with Google, and partner plugins."),
            ("Model Context Protocol (MCP)", "https://antigravity.google/docs/mcp/", "Official Docs", "OAuth sign-in, mcp(server/tool) permissions, lazy vs. eager loading, and setup."),
            ("MCP Apps (Interactive Panels)", "https://antigravity.google/docs/mcp-apps/", "Official Docs", "Clickable visual screens paired with MCP connectors in the Antigravity App."),
            ("Build Plugins", "https://antigravity.google/docs/build-plugins/", "Official Docs", "Bundle your own Rules, Skills, and MCP tools into one shareable package."),
            ("Build MCP Servers", "https://antigravity.google/docs/build-mcp-servers/", "Official Docs", "Create custom local or remote MCP connectors."),
            ("Build with Google", "https://antigravity.google/docs/build-with-google/", "Official Docs", "Curated Google ecosystem bundles combining skills and MCP servers."),
            ("Model Context Protocol Official Site", "https://modelcontextprotocol.io", "Outside Standard", "The open industry standard behind MCP connectors across AI tools."),
        ],
    ),
    (
        "Automations, Sidecars & Unattended Safety",
        "Run hands-free morning digests and weekly check-ins with narrow scoped permissions.",
        [
            ("Automation Command (/automation)", "https://antigravity.google/docs/commands/automation/", "Official Docs", "Create persistent recurring background jobs with timezone pinning and test runs."),
            ("Schedule Command (/schedule)", "https://antigravity.google/docs/commands/schedule/", "Official Docs", "Set one-time timers and recurring loops inside an active chat."),
            ("Sidecars", "https://antigravity.google/docs/sidecars/", "Official Docs", "How scheduled and event-driven background processes work under the hood."),
            ("Permissions and Unattended Runs", "https://antigravity.google/docs/learn/permissions-and-unattended-runs/", "Official Docs", "Compare Request Review, Auto, Turbo, /schedule, /automation, and agy -p."),
            ("Permissions Reference", "https://antigravity.google/docs/permissions/", "Official Docs", "Deny > Ask > Allow priority rules across files, commands, URLs, and MCP tools."),
            ("Terminal Sandbox", "https://antigravity.google/docs/sandbox/", "Official Docs", "OS-level isolation protecting sensitive files and blocking unapproved network access."),
            ("Remote Agents (Cloud Automations)", "https://antigravity.google/docs/remote-agents/", "Official Docs", "Run cloud schedules when your laptop is closed (Pro, Ultra, or eligible work plans)."),
            ("Working Remotely", "https://antigravity.google/docs/learn/working-remotely/", "Official Docs", "Compare Remote Control, Remote Agents, and SSH workflows."),
            ("Plans, Quotas & Availability", "https://antigravity.google/docs/plans/", "Official Docs", "Compare Free, Google AI Plus, Pro, and Ultra feature availability."),
        ],
    ),
    (
        "Hands-On Codelab & Knowledge Worker Blueprints",
        "Guided outside tutorials and real-world templates to accelerate your first week.",
        [
            ("Google Codelab: Getting Started with Google Antigravity", "https://codelabs.developers.google.com/getting-started-google-antigravity", "Outside Codelab", "20–30 minute hands-on walkthrough of setup, projects, MCP approvals, and Skills."),
            ("Google Cloud Guide: Antigravity for Knowledge Workers", "https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d", "Outside Guide", "John O'Donnell's real-world blueprints for Rules, Skills, Workspace, and Automations."),
        ],
    ),
    (
        "Models, Thinking Levels & Release Monitoring",
        "Pick the right model and reasoning budget, and track new launches automatically.",
        [
            ("Choose a Model", "https://antigravity.google/docs/models/", "Official Docs", "Live lineup, thinking levels (Low/Medium/High/Extra), Orchestrator, and plan availability."),
            ("Business & Enterprise Models", "https://antigravity.google/docs/business/models/", "Official Docs", "Admin-enabled models, hybrid execution, and Enterprise/Workspace PAYG catalog."),
            ("Changelog & Release Notes", "https://antigravity.google/docs/changelog/", "Official Docs", "Full release notes for Antigravity App, CLI, IDE extensions, SDK, and models."),
            ("Releases JSON Feed", "https://antigravity.google/api/releases.json", "Official API", "Machine-readable release feed ideal for weekly /automation checks."),
        ],
    ),
    (
        "Models, Thinking Levels & Live Monitoring",
        "Pick the right model and reasoning budget for every job—and monitor new releases automatically.",
        [
            ("Choose a Model", "https://antigravity.google/docs/models/", "Official Docs", "Full Antigravity model catalog (Neon, Carbon, Helium, Hydrogen, Orchestrator, Claude 5.5) and BYOK."),
            ("Business & Enterprise Models", "https://antigravity.google/docs/business/models/", "Official Docs", "Google Workspace Team, PAYG, and Enterprise model availability and third-party Claude setup."),
            ("Effort Command (/effort)", "https://antigravity.google/docs/cli/commands/effort/", "Official Docs", "Configure low, medium, high, xhigh, and max reasoning effort budgets in the CLI."),
            ("Antigravity Releases JSON Feed", "https://antigravity.google/api/releases.json", "Official Feed", "Machine-readable release feed for tracking newly launched models and client updates."),
        ],
    ),
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def strip_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Strip leading YAML frontmatter block if present."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}, text
    meta: Dict[str, str] = {}
    for raw in lines[1:end_idx]:
        if ":" in raw:
            k, v = raw.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def slugify(text: str) -> str:
    clean = re.sub(r"`([^`]*)`", r"\1", text)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = re.sub(r"[^\w\s-]", "", clean.lower())
    clean = re.sub(r"[\s_-]+", "-", clean).strip("-")
    return clean or "section"


def estimate_reading_minutes(text: str) -> int:
    words = len(re.findall(r"\S+", text))
    return max(2, math.ceil(words / 210))


def extract_title_and_summary(md_text: str, fallback_title: str) -> Tuple[str, str]:
    title = fallback_title
    summary = ""
    lines = md_text.splitlines()
    for line in lines:
        s = line.strip()
        if s.startswith("# "):
            title = s[2:].strip()
            break
    for line in lines:
        s = line.strip()
        if not s or s.startswith("#") or s.startswith(">") or s.startswith("|") or s.startswith("---"):
            continue
        if s.startswith("**Official source") or s.startswith("**Surface") or s.startswith("**Core goal") or s.startswith("**Audience") or s.startswith("**Format") or s.startswith("**Modules") or s.startswith("**Total Duration") or s.startswith("**Prerequisite") or s.startswith("**Working Subtitle") or s.startswith("**Instructor Prep"):
            continue
        # Strip inline markdown for clean summary card
        plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        plain = re.sub(r"[*_`]", "", plain)
        summary = plain[:155].rstrip() + ("…" if len(plain) > 155 else "")
        break
    return title, summary


# ---------------------------------------------------------------------------
# Lightweight Zero-Dependency Markdown -> HTML Converter
# ---------------------------------------------------------------------------

def render_markdown(
    md_text: str,
    link_rewriter: Callable[[str], str] | None = None,
) -> Tuple[str, List[Tuple[int, str, str]]]:
    """Convert Markdown text to HTML and return (html_str, toc_entries).

    toc_entries is a list of (level, slug, plain_heading_text) for h2 headings.
    """
    _, md_text = strip_frontmatter(md_text)
    lines = md_text.replace("\r\n", "\n").split("\n")
    out: List[str] = []
    toc: List[Tuple[int, str, str]] = []
    used_slugs: Dict[str, int] = {}

    def unique_slug(raw_text: str) -> str:
        base = slugify(raw_text)
        n = used_slugs.get(base, 0)
        used_slugs[base] = n + 1
        return base if n == 0 else f"{base}-{n}"

    def render_inline(text: str) -> str:
        # Preserve inline code spans first using unique placeholders
        code_tokens: List[str] = []

        def _code_sub(m: re.Match[str]) -> str:
            idx = len(code_tokens)
            code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
            return f"\x00CODE{idx}\x00"

        text = re.sub(r"`([^`]+)`", _code_sub, text)

        # Escape HTML outside code tokens
        text = html.escape(text)

        # Links: [label](url)
        def _link_sub(m: re.Match[str]) -> str:
            label = m.group(1)
            raw_url = html.unescape(m.group(2)).strip()
            url = link_rewriter(raw_url) if link_rewriter else raw_url
            is_ext = url.startswith("http://") or url.startswith("https://")
            attrs = ' target="_blank" rel="noopener"' if is_ext else ""
            ext_icon = ' <span class="ext-arrow" aria-hidden="true">↗</span>' if is_ext else ""
            return f'<a href="{html.escape(url, quote=True)}"{attrs}>{label}{ext_icon}</a>'

        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_sub, text)

        # Bold + italic
        text = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", text)
        text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
        text = re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"<em>\1</em>", text)

        # Restore code tokens
        for idx, tok in enumerate(code_tokens):
            text = text.replace(f"\x00CODE{idx}\x00", tok)
        return text

    def is_table_sep(line: str) -> bool:
        s = line.strip()
        if "|" not in s:
            return False
        cells = [c.strip() for c in s.strip("|").split("|")]
        return bool(cells) and all(re.match(r"^:?-{2,}:?$", c) for c in cells)

    def split_table_row(line: str) -> List[str]:
        s = line.strip().strip("|")
        return [c.strip() for c in s.split("|")]

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Blank line
        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            code_lines: List[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            code_raw = "\n".join(code_lines)
            lang_label = html.escape(lang) if lang else "text"
            out.append(
                f'<div class="code-wrap">'
                f'<div class="code-bar"><span class="code-lang">{lang_label}</span>'
                f'<button type="button" class="copy-btn" data-copy-target="next">Copy</button></div>'
                f'<pre><code>{html.escape(code_raw)}</code></pre>'
                f'</div>'
            )
            continue

        # Horizontal rule
        if re.match(r"^(\*{3,}|-{3,}|_{3,})$", stripped):
            out.append("<hr />")
            i += 1
            continue

        # Heading
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            raw_h = hm.group(2).strip()
            sid = unique_slug(raw_h)
            if lvl == 2:
                plain_h = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", raw_h)
                plain_h = re.sub(r"[*_`]", "", plain_h)
                toc.append((lvl, sid, plain_h))
            out.append(f'<h{lvl} id="{sid}">{render_inline(raw_h)}</h{lvl}>')
            i += 1
            continue

        # Blockquote (collect contiguous lines)
        if stripped.startswith(">"):
            bq_lines: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].lstrip()))
                i += 1
            inner_html, _ = render_markdown("\n".join(bq_lines), link_rewriter=link_rewriter)
            out.append(f'<blockquote class="callout">{inner_html}</blockquote>')
            continue

        # Markdown Table
        if "|" in stripped and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = split_table_row(line)
            i += 2  # skip header + separator
            rows: List[List[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{render_inline(h)}</th>" for h in headers)
            tbody_rows: List[str] = []
            for r in rows:
                # pad/truncate to header count
                cells = r + [""] * max(0, len(headers) - len(r))
                tds = "".join(f"<td>{render_inline(c)}</td>" for c in cells[: len(headers)])
                tbody_rows.append(f"<tr>{tds}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
            )
            continue

        # Lists (supports simple nested indent of 2+ spaces)
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", line):
            def parse_list(start_idx: int, base_indent: int) -> Tuple[str, int]:
                first_m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[start_idx])
                assert first_m is not None
                is_ordered = first_m.group(2).endswith(".")
                tag = "ol" if is_ordered else "ul"
                items_html: List[str] = []
                idx = start_idx

                while idx < n:
                    cur = lines[idx]
                    if not cur.strip():
                        # Look ahead: continue list only if next non-empty line is a list item at >= base_indent
                        look = idx + 1
                        while look < n and not lines[look].strip():
                            look += 1
                        if look < n and re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[look]):
                            lm = re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[look])
                            if lm and len(lm.group(1)) >= base_indent:
                                idx = look
                                continue
                        break

                    m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", cur)
                    if not m:
                        # Continuation paragraph indented under current item
                        if items_html and len(cur) - len(cur.lstrip()) > base_indent:
                            items_html[-1] = items_html[-1][:-5] + f"<br />{render_inline(cur.strip())}</li>"
                            idx += 1
                            continue
                        break

                    indent = len(m.group(1))
                    if indent < base_indent:
                        break
                    if indent > base_indent:
                        # Nested list attached to previous li
                        sub_html, idx = parse_list(idx, indent)
                        if items_html:
                            items_html[-1] = items_html[-1][:-5] + sub_html + "</li>"
                        else:
                            items_html.append(f"<li>{sub_html}</li>")
                        continue

                    item_ordered = m.group(2).endswith(".")
                    if item_ordered != is_ordered:
                        break

                    content = m.group(3).strip()
                    chk = re.match(r"^\[([ xX])\]\s+(.*)$", content)
                    if chk:
                        checked = chk.group(1).lower() == "x"
                        box = "☑" if checked else "☐"
                        cls = ' class="task-item done"' if checked else ' class="task-item"'
                        items_html.append(
                            f'<li{cls}><span class="task-box" aria-hidden="true">{box}</span> {render_inline(chk.group(2))}</li>'
                        )
                    else:
                        items_html.append(f"<li>{render_inline(content)}</li>")
                    idx += 1

                return f"<{tag}>{''.join(items_html)}</{tag}>", idx

            list_html, i = parse_list(i, len(line) - len(line.lstrip()))
            out.append(list_html)
            continue

        # Paragraph (collect consecutive plain lines)
        para_lines: List[str] = []
        while i < n:
            cl = lines[i]
            cs = cl.strip()
            if (
                not cs
                or cs.startswith("#")
                or cs.startswith("```")
                or cs.startswith(">")
                or re.match(r"^(\*{3,}|-{3,}|_{3,})$", cs)
                or re.match(r"^(\s*)([-*]|\d+\.)\s+", cl)
                or ("|" in cs and i + 1 < n and is_table_sep(lines[i + 1]))
            ):
                break
            para_lines.append(cs)
            i += 1
        joined = " ".join(para_lines)
        out.append(f"<p>{render_inline(joined)}</p>")

    return "\n".join(out), toc


# ---------------------------------------------------------------------------
# HTML Layout & Shared Chrome
# ---------------------------------------------------------------------------

def make_layout(
    *,
    title: str,
    prefix: str,
    active_nav: str,
    body_html: str,
    page_class: str = "",
) -> str:
    """Wrap page content in the shared calm editorial layout."""
    def nav_cls(key: str) -> str:
        return ' class="active"' if active_nav == key else ""

    admin_cls = "admin-btn active" if active_nav == "admin" else "admin-btn"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)} — Antigravity Crash Course</title>
  <link rel="stylesheet" href="{prefix}assets/style.css" />
</head>
<body class="{html.escape(page_class)}">
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{prefix}index.html">
        <span class="brand-mark" aria-hidden="true">A</span>
        <span class="brand-text">Antigravity Crash Course</span>
      </a>
      <nav class="main-nav" aria-label="Primary navigation">
        <a href="{prefix}index.html"{nav_cls("home")}>Home</a>
        <a href="{prefix}guides/index.html"{nav_cls("guides")}>Plain-English Guides</a>
        <a href="{prefix}starter-kit/index.html"{nav_cls("starter-kit")}>Starter Kit</a>
        <a href="{prefix}resources/index.html"{nav_cls("resources")}>Official Resources</a>
      </nav>
      <div class="header-actions">
        <a href="{prefix}admin/index.html" class="{admin_cls}" title="Admin &amp; Instructor Hub">
          <span class="admin-dot" aria-hidden="true"></span>
          Admin
        </a>
      </div>
    </div>
  </header>

  <main class="page-shell">
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="footer-inner">
      <p><strong>Antigravity Crash Course</strong> — Plain-English guides for knowledge work, plugins, and automations.</p>
      <p class="footer-links">
        <a href="{prefix}guides/index.html">Guides</a> ·
        <a href="{prefix}starter-kit/index.html">Starter Kit</a> ·
        <a href="{prefix}resources/index.html">Official Resources</a> ·
        <a href="https://antigravity.google/docs/learn/" target="_blank" rel="noopener">antigravity.google/docs ↗</a>
      </p>
    </div>
  </footer>

  <script src="{prefix}assets/app.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Assets (CSS & JS)
# ---------------------------------------------------------------------------

STYLE_CSS = """\
:root {
  --bg: #fafaf9;
  --surface: #ffffff;
  --surface-muted: #f5f5f4;
  --ink: #1c1917;
  --ink-muted: #57534e;
  --ink-soft: #78716c;
  --border: #e7e5e4;
  --accent: #2563eb;
  --accent-hover: #1d4ed8;
  --accent-soft: #eff6ff;
  --accent-border: #bfdbfe;
  --ok-bg: #ecfdf5;
  --ok-ink: #047857;
  --ok-border: #a7f3d0;
  --warn-bg: #fffbeb;
  --warn-ink: #92400e;
  --warn-border: #fde68a;
  --radius: 12px;
  --radius-sm: 8px;
  --shadow: 0 1px 2px rgba(28, 25, 23, 0.05), 0 4px 12px rgba(28, 25, 23, 0.03);
  --max-w: 1080px;
}

*, *::before, *::after { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, "Helvetica Neue", Arial, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.65;
  font-size: 16px;
}

a {
  color: var(--accent);
  text-decoration: none;
}
a:hover { text-decoration: underline; }

.ext-arrow {
  font-size: 0.78em;
  opacity: 0.7;
  display: inline-block;
}

/* Header */
.site-header {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(250, 250, 249, 0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
}

.header-inner {
  max-width: var(--max-w);
  margin: 0 auto;
  padding: 0.75rem 1.25rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  color: var(--ink);
  font-weight: 700;
  font-size: 1rem;
  letter-spacing: -0.01em;
}
.brand:hover { text-decoration: none; }

.brand-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 8px;
  background: var(--accent);
  color: #fff;
  font-size: 0.92rem;
  font-weight: 800;
}

.main-nav {
  display: flex;
  align-items: center;
  gap: 0.25rem;
  margin-left: auto;
  flex-wrap: wrap;
}

.main-nav a {
  color: var(--ink-muted);
  font-size: 0.92rem;
  font-weight: 500;
  padding: 0.42rem 0.72rem;
  border-radius: 999px;
  transition: background 0.15s, color 0.15s;
}
.main-nav a:hover {
  background: var(--surface-muted);
  color: var(--ink);
  text-decoration: none;
}
.main-nav a.active {
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 600;
}

.header-actions {
  margin-left: 0.5rem;
}

.admin-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.38rem 0.8rem;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--ink-muted);
  font-size: 0.84rem;
  font-weight: 600;
  transition: border-color 0.15s, color 0.15s, background 0.15s;
}
.admin-btn:hover {
  border-color: var(--ink-soft);
  color: var(--ink);
  text-decoration: none;
}
.admin-btn.active {
  background: var(--ink);
  color: #fff;
  border-color: var(--ink);
}
.admin-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #94a3b8;
}
.admin-btn.active .admin-dot {
  background: #34d399;
}

/* Main container */
.page-shell {
  max-width: var(--max-w);
  margin: 0 auto;
  padding: 2rem 1.25rem 4rem;
}

/* Hero */
.hero {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 2.5rem 2.25rem;
  box-shadow: var(--shadow);
  margin-bottom: 2rem;
}
.eyebrow {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--accent);
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  padding: 0.25rem 0.65rem;
  border-radius: 999px;
  margin-bottom: 1rem;
}
.hero h1 {
  font-size: clamp(1.85rem, 3.6vw, 2.65rem);
  line-height: 1.15;
  letter-spacing: -0.025em;
  margin: 0 0 0.85rem;
}
.hero-lead {
  color: var(--ink-muted);
  font-size: 1.1rem;
  max-width: 68ch;
  margin: 0 0 1.5rem;
}
.btn-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}
.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.65rem 1.15rem;
  border-radius: var(--radius-sm);
  font-weight: 600;
  font-size: 0.95rem;
  cursor: pointer;
  border: 1px solid transparent;
  transition: background 0.15s, border-color 0.15s, transform 0.05s;
}
.btn:hover { text-decoration: none; }
.btn:active { transform: translateY(1px); }
.btn-primary {
  background: var(--accent);
  color: #fff;
}
.btn-primary:hover { background: var(--accent-hover); }
.btn-secondary {
  background: var(--surface);
  color: var(--ink);
  border-color: var(--border);
}
.btn-secondary:hover { background: var(--surface-muted); border-color: #d6d3d1; }

/* Sections & Grids */
.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1rem;
  margin: 2.25rem 0 1rem;
  flex-wrap: wrap;
}
.section-head h2 {
  margin: 0;
  font-size: 1.38rem;
  letter-spacing: -0.015em;
}
.section-head p {
  margin: 0.25rem 0 0;
  color: var(--ink-muted);
  font-size: 0.95rem;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 1rem;
}
.grid-2 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1rem;
}

.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem 1.35rem;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  transition: border-color 0.15s, transform 0.15s;
}
a.card:hover {
  border-color: var(--accent-border);
  transform: translateY(-2px);
  text-decoration: none;
}
.card h3 {
  margin: 0;
  font-size: 1.06rem;
  color: var(--ink);
  line-height: 1.3;
}
.card p {
  margin: 0;
  color: var(--ink-muted);
  font-size: 0.92rem;
}
.card-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.2rem;
}
.step-num {
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--accent);
  background: var(--accent-soft);
  padding: 0.15rem 0.55rem;
  border-radius: 999px;
}
.pill {
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--ink-soft);
  background: var(--surface-muted);
  padding: 0.16rem 0.55rem;
  border-radius: 999px;
}
.pill-ok {
  background: var(--ok-bg);
  color: var(--ok-ink);
  border: 1px solid var(--ok-border);
}
.pill-warn {
  background: var(--warn-bg);
  color: var(--warn-ink);
  border: 1px solid var(--warn-border);
}

.card-foot {
  margin-top: auto;
  padding-top: 0.6rem;
  font-size: 0.87rem;
  font-weight: 600;
  color: var(--accent);
}

/* Spotlight Cards */
.spotlight {
  background: linear-gradient(135deg, #eff6ff 0%, #ffffff 65%);
  border: 1px solid var(--accent-border);
}

/* Breadcrumb & Article Layout */
.breadcrumb {
  font-size: 0.86rem;
  color: var(--ink-soft);
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.4rem;
  flex-wrap: wrap;
}
.breadcrumb a { color: var(--ink-muted); }

.article-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 240px;
  gap: 2rem;
  align-items: start;
}
.article-layout.no-toc {
  grid-template-columns: minmax(0, 820px);
}

.article-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 2rem 2.25rem;
  box-shadow: var(--shadow);
  min-width: 0;
}

.article-card h1 {
  font-size: clamp(1.55rem, 3vw, 2.05rem);
  letter-spacing: -0.02em;
  line-height: 1.2;
  margin: 0.25rem 0 0.75rem;
}
.article-card h2 {
  font-size: 1.32rem;
  margin: 2rem 0 0.7rem;
  padding-top: 0.4rem;
  border-top: 1px solid var(--surface-muted);
  letter-spacing: -0.01em;
}
.article-card h3 {
  font-size: 1.08rem;
  margin: 1.4rem 0 0.45rem;
}
.article-card h4 {
  font-size: 0.98rem;
  margin: 1.1rem 0 0.35rem;
}
.article-card p { margin: 0.65rem 0; }
.article-card ul, .article-card ol {
  margin: 0.6rem 0 0.9rem;
  padding-left: 1.45rem;
}
.article-card li { margin: 0.32rem 0; }
.article-card li.task-item {
  list-style: none;
  margin-left: -1.1rem;
}
.task-box { color: var(--accent); margin-right: 0.3rem; }

.article-card hr {
  border: 0;
  border-top: 1px solid var(--border);
  margin: 1.75rem 0;
}

.article-card code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.87em;
  background: var(--surface-muted);
  border: 1px solid var(--border);
  padding: 0.1rem 0.35rem;
  border-radius: 5px;
}

.callout {
  margin: 1.1rem 0;
  padding: 0.95rem 1.15rem;
  background: var(--accent-soft);
  border-left: 4px solid var(--accent);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  color: var(--ink);
}
.callout p { margin: 0.3rem 0; }

/* Code blocks */
.code-wrap {
  margin: 1rem 0;
  border: 1px solid #d6d3d1;
  border-radius: var(--radius-sm);
  overflow: hidden;
  background: #1c1917;
  color: #f5f5f4;
}
.code-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.4rem 0.8rem;
  background: #292524;
  border-bottom: 1px solid #44403c;
  font-size: 0.78rem;
  color: #d6d3d1;
}
.copy-btn {
  background: #44403c;
  color: #fafaf9;
  border: 1px solid #57534e;
  border-radius: 5px;
  padding: 0.2rem 0.55rem;
  font-size: 0.76rem;
  font-weight: 600;
  cursor: pointer;
}
.copy-btn:hover { background: #57534e; }
.code-wrap pre {
  margin: 0;
  padding: 0.95rem 1rem;
  overflow-x: auto;
  font-size: 0.86rem;
  line-height: 1.55;
}
.code-wrap code {
  background: transparent;
  border: 0;
  padding: 0;
  color: inherit;
  font-size: inherit;
}

/* Tables */
.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 1rem 0;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.9rem;
}
th, td {
  text-align: left;
  padding: 0.65rem 0.8rem;
  border-bottom: 1px solid var(--border);
  vertical-align: top;
}
th {
  background: var(--surface-muted);
  font-weight: 600;
  color: var(--ink);
}
tr:last-child td { border-bottom: 0; }

/* Sticky TOC */
.toc-panel {
  position: sticky;
  top: 4.75rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem 1.1rem;
  font-size: 0.86rem;
}
.toc-title {
  font-weight: 700;
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-soft);
  margin: 0 0 0.6rem;
}
.toc-panel ul {
  list-style: none;
  margin: 0;
  padding: 0;
}
.toc-panel li { margin: 0.38rem 0; }
.toc-panel a { color: var(--ink-muted); }
.toc-panel a:hover { color: var(--accent); }

/* Prev / Next */
.pager {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-top: 1.5rem;
}
.pager a {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
  padding: 1rem 1.15rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  color: var(--ink);
}
.pager a:hover {
  border-color: var(--accent-border);
  text-decoration: none;
}
.pager .next { text-align: right; }
.pager-label {
  font-size: 0.76rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-soft);
  font-weight: 700;
}
.pager-title { font-weight: 600; color: var(--accent); }

/* Starter Kit Template Cards */
.kit-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 1.5rem;
  box-shadow: var(--shadow);
  margin-bottom: 1.5rem;
}
.kit-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  margin-bottom: 0.9rem;
}
.kit-head h2 { margin: 0 0 0.25rem; font-size: 1.25rem; }
.kit-head p { margin: 0; color: var(--ink-muted); font-size: 0.92rem; }
.kit-actions { display: flex; gap: 0.5rem; flex-wrap: wrap; }
.kit-path {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.82rem;
  color: var(--ink-soft);
  margin-bottom: 0.6rem;
}

/* Admin Panel */
.admin-banner {
  background: var(--ink);
  color: #fafaf9;
  border-radius: 14px;
  padding: 1.65rem 2rem;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
}
.admin-banner h1 { margin: 0 0 0.3rem; font-size: 1.6rem; }
.admin-banner p { margin: 0; color: #d6d3d1; font-size: 0.95rem; }
.stat-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 0.9rem;
  margin: 1rem 0 1.5rem;
}
.stat-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem 1.15rem;
}
.stat-val {
  font-size: 1.55rem;
  font-weight: 800;
  color: var(--ink);
  line-height: 1.2;
}
.stat-label {
  font-size: 0.82rem;
  color: var(--ink-soft);
  margin-top: 0.2rem;
}

/* Footer */
.site-footer {
  border-top: 1px solid var(--border);
  background: var(--surface);
  padding: 1.6rem 1.25rem;
  color: var(--ink-muted);
  font-size: 0.88rem;
}
.footer-inner {
  max-width: var(--max-w);
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
}
.footer-inner p { margin: 0; }

/* Responsive */
@media (max-width: 900px) {
  .article-layout { grid-template-columns: 1fr; }
  .toc-panel { position: static; order: -1; }
  .article-card { padding: 1.35rem 1.25rem; }
  .hero { padding: 1.75rem 1.35rem; }
  .main-nav { margin-left: 0; order: 3; width: 100%; }
  .header-actions { margin-left: auto; }
  .pager { grid-template-columns: 1fr; }
  .pager .next { text-align: left; }
}

/* Print-friendly Instructor Handouts & Run-of-Show */
@media print {
  .site-header, .site-footer, .toc-panel, .pager, .copy-btn, .print-hide {
    display: none !important;
  }
  body { background: #fff; font-size: 11pt; }
  .page-shell { max-width: 100%; padding: 0; }
  .article-layout { display: block; }
  .article-card { border: 0; box-shadow: none; padding: 0; }
  .code-wrap { background: #f5f5f4; color: #1c1917; border-color: #d6d3d1; }
  .code-bar { background: #e7e5e4; color: #1c1917; }
}
"""

APP_JS = """\
(function () {
  function flashLabel(btn, text) {
    const orig = btn.dataset.origLabel || btn.textContent;
    btn.dataset.origLabel = orig;
    btn.textContent = text;
    btn.disabled = true;
    setTimeout(() => {
      btn.textContent = orig;
      btn.disabled = false;
    }, 1500);
  }

  function copyText(text, btn) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(
        () => flashLabel(btn, "Copied!"),
        () => fallbackCopy(text, btn)
      );
    } else {
      fallbackCopy(text, btn);
    }
  }

  function fallbackCopy(text, btn) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try {
      document.execCommand("copy");
      flashLabel(btn, "Copied!");
    } catch (e) {
      flashLabel(btn, "Press Ctrl+C");
    }
    document.body.removeChild(ta);
  }

  // Copy buttons on fenced code blocks
  document.querySelectorAll(".copy-btn[data-copy-target='next']").forEach((btn) => {
    btn.addEventListener("click", () => {
      const wrap = btn.closest(".code-wrap");
      const code = wrap && wrap.querySelector("pre code");
      if (code) copyText(code.textContent, btn);
    });
  });

  // Starter Kit copy & download buttons
  document.querySelectorAll("[data-template-copy]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-template-copy");
      const el = document.getElementById(id);
      if (el) copyText(el.value, btn);
    });
  });

  document.querySelectorAll("[data-template-download]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-template-download");
      const filename = btn.getAttribute("data-filename") || "template.md";
      const el = document.getElementById(id);
      if (!el) return;
      const blob = new Blob([el.value], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      flashLabel(btn, "Downloaded!");
    });
  });

  // Print buttons (for Instructor run-of-show & cheat sheet)
  document.querySelectorAll("[data-print-page]").forEach((btn) => {
    btn.addEventListener("click", () => window.print());
  });
})();
"""


# ---------------------------------------------------------------------------
# Link Rewriters (keep every internal link valid across file:// & subpath hosting)
# ---------------------------------------------------------------------------

def make_guide_link_rewriter() -> Callable[[str], str]:
    def rewrite(url: str) -> str:
        if url.startswith(("http://", "https://", "mailto:", "#")):
            return url
        if url.startswith("../starter-kit/"):
            return "../starter-kit/index.html"
        if url.startswith("./") and url.endswith(".md"):
            return "./" + url[2:-3] + ".html"
        if url.endswith(".md") and "/" not in url:
            return "./" + url[:-3] + ".html"
        return url
    return rewrite


def make_course_link_rewriter() -> Callable[[str], str]:
    mapping = {
        "./course-blueprint.md": "./course-blueprint.html",
        "./session-1-from-chat-to-agent.md": "./lab-1.html",
        "./session-2-sops-tools-and-automations.md": "./lab-2.html",
    }

    def rewrite(url: str) -> str:
        if url.startswith(("http://", "https://", "mailto:", "#")):
            return url
        if url in mapping:
            return mapping[url]
        if url.startswith("../starter-kit/"):
            return "../starter-kit/index.html"
        if url.startswith("../guides/") and url.endswith(".md"):
            return "../guides/" + Path(url).stem + ".html"
        return url
    return rewrite


# ---------------------------------------------------------------------------
# Build Functions
# ---------------------------------------------------------------------------

def build_site() -> None:
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)

    (SITE_DIR / "assets").mkdir(parents=True)
    (SITE_DIR / "guides").mkdir(parents=True)
    (SITE_DIR / "starter-kit").mkdir(parents=True)
    (SITE_DIR / "resources").mkdir(parents=True)
    (SITE_DIR / "admin").mkdir(parents=True)

    # Write static assets
    (SITE_DIR / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (SITE_DIR / "assets" / "app.js").write_text(APP_JS, encoding="utf-8")

    # 1. Auto-discover and build guides
    guide_files = sorted(GUIDES_DIR.glob("*.md"))
    guides_meta: List[Dict[str, object]] = []
    for gf in guide_files:
        raw = gf.read_text(encoding="utf-8")
        slug = gf.stem
        fallback_title = slug.replace("-", " ").title()
        title, summary = extract_title_and_summary(raw, fallback_title)
        mins = estimate_reading_minutes(raw)
        num_match = re.match(r"^(\d+)", slug)
        num_label = f"Guide {num_match.group(1)}" if num_match else "Guide"
        guides_meta.append(
            {
                "path": gf,
                "slug": slug,
                "filename": f"{slug}.html",
                "title": title,
                "summary": summary,
                "mins": mins,
                "num_label": num_label,
                "raw": raw,
            }
        )

    guide_rewriter = make_guide_link_rewriter()
    for idx, gm in enumerate(guides_meta):
        content_html, toc = render_markdown(str(gm["raw"]), link_rewriter=guide_rewriter)
        toc_html = ""
        if toc:
            toc_items = "".join(
                f'<li><a href="#{html.escape(sid)}">{html.escape(label)}</a></li>'
                for _, sid, label in toc
            )
            toc_html = f'<aside class="toc-panel" aria-label="On this page"><p class="toc-title">On this page</p><ul>{toc_items}</ul></aside>'

        prev_html = '<div></div>'
        if idx > 0:
            p = guides_meta[idx - 1]
            prev_html = (
                f'<a href="./{p["filename"]}" class="prev">'
                f'<span class="pager-label">← Previous</span>'
                f'<span class="pager-title">{html.escape(str(p["title"]))}</span></a>'
            )
        next_html = '<div></div>'
        if idx + 1 < len(guides_meta):
            nx = guides_meta[idx + 1]
            next_html = (
                f'<a href="./{nx["filename"]}" class="next">'
                f'<span class="pager-label">Next →</span>'
                f'<span class="pager-title">{html.escape(str(nx["title"]))}</span></a>'
            )

        body = f"""
<div class="breadcrumb">
  <a href="../index.html">Home</a> <span>/</span>
  <a href="./index.html">Plain-English Guides</a> <span>/</span>
  <span>{html.escape(str(gm["num_label"]))}</span>
</div>

<div class="article-layout">
  <div class="article-main">
    <article class="article-card">
      <div class="card-meta">
        <span class="step-num">{html.escape(str(gm["num_label"]))}</span>
        <span class="pill">~{gm["mins"]} min read</span>
      </div>
      {content_html}
    </article>
    <nav class="pager" aria-label="Lesson navigation">
      {prev_html}
      {next_html}
    </nav>
  </div>
  {toc_html}
</div>
"""
        page = make_layout(
            title=str(gm["title"]),
            prefix="../",
            active_nav="guides",
            body_html=body,
        )
        (SITE_DIR / "guides" / str(gm["filename"])).write_text(page, encoding="utf-8")

    # 2. Guides Hub (/guides/index.html)
    guide_cards_hub = []
    for gm in guides_meta:
        guide_cards_hub.append(
            f'<a class="card" href="./{gm["filename"]}">'
            f'<div class="card-meta"><span class="step-num">{html.escape(str(gm["num_label"]))}</span>'
            f'<span class="pill">~{gm["mins"]} min read</span></div>'
            f'<h3>{html.escape(str(gm["title"]))}</h3>'
            f'<p>{html.escape(str(gm["summary"]))}</p>'
            f'<span class="card-foot">Read guide →</span></a>'
        )

    guides_hub_body = f"""
<div class="breadcrumb">
  <a href="../index.html">Home</a> <span>/</span>
  <span>Plain-English Guides</span>
</div>

<div class="hero" style="padding: 1.9rem 2rem;">
  <span class="eyebrow">Student Pre-Reading Track</span>
  <h1>Plain-English Learning Guides</h1>
  <p class="hero-lead">Work through these {len(guides_meta)} short, jargon-free guides in order. Each guide links out to the official Antigravity documentation, Google Codelab, and outside standards whenever you want to go deeper.</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="./{guides_meta[0]["filename"]}">Start {html.escape(str(guides_meta[0]["num_label"]))} →</a>
    <a class="btn btn-secondary" href="../resources/index.html">Browse All Official Links</a>
  </div>
</div>

<div class="grid-2">
  {"".join(guide_cards_hub)}
</div>

<div class="section-head">
  <div>
    <h2>Source Map: The 7 Starting Resources</h2>
    <p>Every guide above distills these verified official and community resources.</p>
  </div>
</div>

<div class="article-card" style="padding: 0; overflow: hidden;">
  <div class="table-wrap" style="margin: 0; border: 0; border-radius: 0;">
    <table>
      <thead>
        <tr><th>Starting Resource</th><th>Covered In</th><th>Why It Matters</th></tr>
      </thead>
      <tbody>
        <tr><td><a href="https://antigravity.google/docs/learn/" target="_blank" rel="noopener">Learn with Antigravity ↗</a></td><td><a href="./01-mental-models.html">Guide 01</a></td><td>Core mental models: agent loop, prompting, context hygiene, and guardrails.</td></tr>
        <tr><td><a href="https://antigravity.google/docs/learn/knowledge-work/" target="_blank" rel="noopener">Getting Started with Knowledge Work ↗</a></td><td><a href="./02-knowledge-work-setup.html">Guide 02</a></td><td>Calmer workspace layout, Workspace connections, Artifacts, and inline comments.</td></tr>
        <tr><td><a href="https://antigravity.google/docs/learn/extending-antigravity/" target="_blank" rel="noopener">Extending Antigravity ↗</a></td><td><a href="./03-the-5-building-blocks.html">Guide 03</a></td><td>Decision guide comparing Rules, Skills, MCP servers, Plugins, and Automations.</td></tr>
        <tr><td><a href="https://antigravity.google/docs/plugins/" target="_blank" rel="noopener">Plugins ↗</a> &amp; <a href="https://antigravity.google/docs/mcp/" target="_blank" rel="noopener">MCP Docs ↗</a></td><td><a href="./04-plugins-and-mcp.html">Guide 04</a></td><td>Connecting Gmail, Calendar, Drive, and partner apps safely via OAuth.</td></tr>
        <tr><td><a href="https://antigravity.google/docs/commands/automation/" target="_blank" rel="noopener">Automations (/automation) ↗</a> &amp; <a href="https://antigravity.google/docs/sidecars/" target="_blank" rel="noopener">Sidecars ↗</a></td><td><a href="./05-automations-sidecars-permissions.html">Guide 05</a></td><td>Recurring schedules, local vs. cloud runs, and scoped unattended permissions.</td></tr>
        <tr><td><a href="https://codelabs.developers.google.com/getting-started-google-antigravity" target="_blank" rel="noopener">Google Codelab: Getting Started ↗</a></td><td><a href="./06-hands-on-lab-and-blueprints.html">Guide 06</a></td><td>20–30 minute hands-on walkthrough of projects, approvals, and your first Skill.</td></tr>
        <tr><td><a href="https://medium.com/google-cloud/using-google-antigravity-as-a-knowledge-worker-tool-rules-skills-workspace-and-automations-0a75c428120d" target="_blank" rel="noopener">Google Cloud Guide: Knowledge Workers ↗</a></td><td><a href="./06-hands-on-lab-and-blueprints.html">Guide 06</a></td><td>Real-world blueprints for Morning Prep Briefs, Draft-Only Triage, and grounding rules.</td></tr>
        <tr><td><a href="https://antigravity.google/docs/models/" target="_blank" rel="noopener">Choose a Model ↗</a> &amp; <a href="https://antigravity.google/api/releases.json" target="_blank" rel="noopener">Releases JSON ↗</a></td><td><a href="./07-models-thinking-levels-and-monitoring.html">Guide 07</a></td><td>Model lineup, thinking levels (Low–Extra), Orchestrator, and automated release tracking.</td></tr>
      </tbody>
    </table>
  </div>
</div>
"""
    (SITE_DIR / "guides" / "index.html").write_text(
        make_layout(
            title="Plain-English Guides",
            prefix="../",
            active_nav="guides",
            body_html=guides_hub_body,
        ),
        encoding="utf-8",
    )

    # 3. Homepage (/index.html)
    home_guide_cards = []
    for gm in guides_meta:
        home_guide_cards.append(
            f'<a class="card" href="./guides/{gm["filename"]}">'
            f'<div class="card-meta"><span class="step-num">{html.escape(str(gm["num_label"]))}</span>'
            f'<span class="pill">~{gm["mins"]} min</span></div>'
            f'<h3>{html.escape(str(gm["title"]))}</h3>'
            f'<p>{html.escape(str(gm["summary"]))}</p>'
            f'<span class="card-foot">Open guide →</span></a>'
        )

    total_mins = sum(int(g["mins"]) for g in guides_meta)
    home_body = f"""
<section class="hero">
  <span class="eyebrow">Flipped-Classroom Crash Course</span>
  <h1>Stop treating Antigravity like a chat window.</h1>
  <p class="hero-lead">Learn how persistent rules, on-demand SOP skills, live Gmail/Calendar/Drive plugins, and background automations fit together—in plain English, with zero coding jargon and direct links to official deep dives.</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="./guides/{guides_meta[0]["filename"]}">Start Guide 01 →</a>
    <a class="btn btn-secondary" href="./starter-kit/index.html">Open Starter Kit</a>
    <a class="btn btn-secondary" href="./resources/index.html">Official Links Directory</a>
  </div>
</section>

<div class="section-head">
  <div>
    <h2>How This Crash Course Works</h2>
    <p>Designed for self-paced learning—and as pre-reading before a small-group hands-on lab.</p>
  </div>
  <span class="pill">~{total_mins} min total reading</span>
</div>

<div class="grid-3">
  <div class="card">
    <div class="card-meta"><span class="step-num">Step 1</span></div>
    <h3>Read the {len(guides_meta)} Plain-English Guides</h3>
    <p>Build a clear mental model before opening any settings—from the agent loop to unattended safety.</p>
  </div>
  <div class="card">
    <div class="card-meta"><span class="step-num">Step 2</span></div>
    <h3>Copy the Starter Kit</h3>
    <p>Grab ready-to-use templates for <code>GEMINI.md</code>, draft-only inbox triage, and calendar meeting prep.</p>
  </div>
  <div class="card">
    <div class="card-meta"><span class="step-num">Step 3</span></div>
    <h3>Build Live in Your Command Desk</h3>
    <p>Test one workflow manually, lock it in with <code>/learn</code>, and schedule a scoped morning <code>/automation</code>.</p>
  </div>
</div>

<div class="section-head">
  <div>
    <h2>Crash-Course Spotlights: Plugins &amp; Automations</h2>
    <p>Jump straight to the two pieces that turn Antigravity into a real operations desk.</p>
  </div>
</div>

<div class="grid-2">
  <a class="card spotlight" href="./guides/04-plugins-and-mcp.html">
    <div class="card-meta"><span class="step-num">Plugins &amp; MCP</span><span class="pill pill-ok">Live Connectors</span></div>
    <h3>What Can You Actually Do With Plugins?</h3>
    <p>Everyday recipes for Gmail, Calendar, Drive, Docs, Sheets, Slides, Notion, Canva, Dropbox, and Docusign—plus safe OAuth habits.</p>
    <span class="card-foot">Explore Plugins guide →</span>
  </a>
  <a class="card spotlight" href="./guides/05-automations-sidecars-permissions.html">
    <div class="card-meta"><span class="step-num">Automations</span><span class="pill pill-warn">Unattended Safety</span></div>
    <h3>5 High-Value Automations to Try First</h3>
    <p>From weekday morning inbox digests to Friday open-loops reviews, with the guided test-run habit that locks down permissions.</p>
    <span class="card-foot">Explore Automations guide →</span>
  </a>
</div>

<div class="section-head">
  <div>
    <h2>All Plain-English Guides</h2>
    <p>Each guide lives on its own page so this library can keep growing over time.</p>
  </div>
  <a href="./guides/index.html">View hub &amp; source map →</a>
</div>

<div class="grid-3">
  {"".join(home_guide_cards)}
</div>
"""
    (SITE_DIR / "index.html").write_text(
        make_layout(
            title="Home",
            prefix="./",
            active_nav="home",
            body_html=home_body,
        ),
        encoding="utf-8",
    )

    # 4. Starter Kit (/starter-kit/index.html)
    templates = [
        (
            "tpl-gemini",
            "GEMINI.md.template",
            "GEMINI.md",
            "Workspace Rules Template (Always-On Handbook)",
            "Save to the root of your separate operations folder (e.g., command-desk/GEMINI.md). Sets your voice, VIP routing, personal vs. business separation, strict draft-only policy, and source-grounding rules.",
            STARTER_DIR / "GEMINI.md.template",
            "command-desk/GEMINI.md",
        ),
        (
            "tpl-inbox",
            "SKILL.md",
            "inbox-triage-SKILL.md",
            "Inbox Triage Skill (Draft-Only SOP)",
            "Place inside .agents/skills/inbox-triage/SKILL.md in your operations folder. Sorts unread Gmail into 4 priority buckets, outputs a Daily Brief citing exact subjects, and stages Gmail drafts without ever sending.",
            STARTER_DIR / "skills" / "inbox-triage" / "SKILL.md",
            "command-desk/.agents/skills/inbox-triage/SKILL.md",
        ),
        (
            "tpl-meeting",
            "SKILL.md",
            "meeting-prep-SKILL.md",
            "Meeting Prep Brief Skill (Read-Only SOP)",
            "Place inside .agents/skills/meeting-prep/SKILL.md. Cross-references today's Google Calendar events with recent Gmail threads and Drive/local docs into a calm one-page prep brief.",
            STARTER_DIR / "skills" / "meeting-prep" / "SKILL.md",
            "command-desk/.agents/skills/meeting-prep/SKILL.md",
        ),
    ]

    kit_blocks = []
    for tid, display_name, download_name, heading, desc, src_path, dest_hint in templates:
        raw_tpl = src_path.read_text(encoding="utf-8")
        kit_blocks.append(
            f'<section class="kit-card">'
            f'<div class="kit-head">'
            f'<div><h2>{html.escape(heading)}</h2><p>{html.escape(desc)}</p></div>'
            f'<div class="kit-actions">'
            f'<button type="button" class="btn btn-primary" data-template-copy="{tid}">Copy Template</button>'
            f'<button type="button" class="btn btn-secondary" data-template-download="{tid}" data-filename="{html.escape(download_name)}">Download</button>'
            f'</div></div>'
            f'<div class="kit-path">Suggested destination: <code>{html.escape(dest_hint)}</code></div>'
            f'<textarea id="{tid}" hidden readonly aria-hidden="true">{html.escape(raw_tpl)}</textarea>'
            f'<div class="code-wrap"><div class="code-bar"><span class="code-lang">{html.escape(display_name)}</span>'
            f'<span style="color:#a8a29e;">Plain Markdown</span></div>'
            f'<pre><code>{html.escape(raw_tpl)}</code></pre></div>'
            f'</section>'
        )

    starter_body = f"""
<div class="breadcrumb">
  <a href="../index.html">Home</a> <span>/</span>
  <span>Starter Kit</span>
</div>

<div class="hero" style="padding: 1.9rem 2rem;">
  <span class="eyebrow">Ready-to-Use Templates</span>
  <h1>Starter Kit Toolkit</h1>
  <p class="hero-lead">Copy or download these three templates directly into your personal or business operations folder (like <code>command-desk/</code>). Every template enforces human review and source grounding by default.</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="../guides/06-hands-on-lab-and-blueprints.html">Follow the 25-Minute Lab →</a>
    <a class="btn btn-secondary" href="../guides/03-the-5-building-blocks.html">How Rules &amp; Skills Fit Together</a>
  </div>
</div>

{"".join(kit_blocks)}
"""
    (SITE_DIR / "starter-kit" / "index.html").write_text(
        make_layout(
            title="Starter Kit",
            prefix="../",
            active_nav="starter-kit",
            body_html=starter_body,
        ),
        encoding="utf-8",
    )

    # 5. Official & Outside Resources Directory (/resources/index.html)
    res_sections = []
    total_links = 0
    for cat_title, cat_desc, links in RESOURCE_CATEGORIES:
        total_links += len(links)
        cards = []
        for l_title, l_url, l_badge, l_note in links:
            badge_cls = "pill pill-ok" if l_badge.startswith("Official") else "pill"
            cards.append(
                f'<a class="card" href="{html.escape(l_url, quote=True)}" target="_blank" rel="noopener">'
                f'<div class="card-meta"><span class="{badge_cls}">{html.escape(l_badge)}</span>'
                f'<span class="ext-arrow" aria-hidden="true">↗</span></div>'
                f'<h3>{html.escape(l_title)}</h3>'
                f'<p>{html.escape(l_note)}</p>'
                f'</a>'
            )
        res_sections.append(
            f'<div class="section-head"><div><h2>{html.escape(cat_title)}</h2>'
            f'<p>{html.escape(cat_desc)}</p></div></div>'
            f'<div class="grid-3">{"".join(cards)}</div>'
        )

    resources_body = f"""
<div class="breadcrumb">
  <a href="../index.html">Home</a> <span>/</span>
  <span>Official Resources</span>
</div>

<div class="hero" style="padding: 1.9rem 2rem;">
  <span class="eyebrow">Verified External Directory</span>
  <h1>Official Docs &amp; Outside Deep Dives</h1>
  <p class="hero-lead">{total_links} verified links across official Google Antigravity documentation, hands-on Google Codelabs, Knowledge Worker guides, and open standards (<code>agentskills.io</code> &amp; <code>modelcontextprotocol.io</code>). All links open in a new tab.</p>
</div>

{"".join(res_sections)}
"""
    (SITE_DIR / "resources" / "index.html").write_text(
        make_layout(
            title="Official Resources",
            prefix="../",
            active_nav="resources",
            body_html=resources_body,
        ),
        encoding="utf-8",
    )

    # 6. Admin / Instructor Suite (/admin/*)
    course_pages = [
        ("course-blueprint.html", COURSE_DIR / "course-blueprint.md", "Course Blueprint", "Flipped-classroom overview, 4-week vs. 1-day schedules, 48-hour prep checklist, and printable analogy cheat sheet."),
        ("lab-1.html", COURSE_DIR / "session-1-from-chat-to-agent.md", "Lab 1: Command Desk & Rules", "Run-of-show, live demo script, Artifact inline-comment exercise, and GEMINI.md workshop coaching."),
        ("lab-2.html", COURSE_DIR / "session-2-sops-tools-and-automations.md", "Lab 2: Skills, Plugins & Automations", "Gmail/Calendar connection walkthrough, manual triage → /learn SOP, and scoped /automation setup."),
    ]

    course_rewriter = make_course_link_rewriter()
    for out_name, src_md, label, _ in course_pages:
        raw_c = src_md.read_text(encoding="utf-8")
        c_html, c_toc = render_markdown(raw_c, link_rewriter=course_rewriter)
        toc_html = ""
        if c_toc:
            items = "".join(f'<li><a href="#{html.escape(sid)}">{html.escape(lbl)}</a></li>' for _, sid, lbl in c_toc)
            toc_html = f'<aside class="toc-panel" aria-label="On this page"><p class="toc-title">Run-of-Show</p><ul>{items}</ul></aside>'

        body = f"""
<div class="breadcrumb print-hide">
  <a href="./index.html">Admin &amp; Instructor Hub</a> <span>/</span>
  <span>{html.escape(label)}</span>
</div>
<div class="btn-row print-hide" style="margin-bottom: 1rem;">
  <a class="btn btn-secondary" href="./index.html">← Back to Admin Hub</a>
  <button type="button" class="btn btn-primary" data-print-page="1">Print / Save PDF</button>
</div>
<div class="article-layout">
  <article class="article-card">{c_html}</article>
  {toc_html}
</div>
"""
        (SITE_DIR / "admin" / out_name).write_text(
            make_layout(
                title=f"Admin — {label}",
                prefix="../",
                active_nav="admin",
                body_html=body,
            ),
            encoding="utf-8",
        )

    total_html_pages = 1 + 1 + len(guides_meta) + 1 + 1 + 1 + len(course_pages)
    build_stamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    admin_course_cards = "".join(
        f'<a class="card" href="./{out_name}">'
        f'<div class="card-meta"><span class="step-num">Instructor</span><span class="pill">Print-Ready</span></div>'
        f'<h3>{html.escape(label)}</h3>'
        f'<p>{html.escape(desc)}</p>'
        f'<span class="card-foot">Open facilitator doc →</span></a>'
        for out_name, _, label, desc in course_pages
    )

    admin_body = f"""
<div class="admin-banner">
  <div>
    <h1>Admin &amp; Instructor Hub</h1>
    <p>Backend tools, flipped-classroom lab runbooks, and optional integration settings—kept out of the main student menu.</p>
  </div>
  <span class="pill" style="background:#292524; color:#fafaf9; border:1px solid #44403c;">Local Static Build</span>
</div>

<div class="stat-grid">
  <div class="stat-card"><div class="stat-val">{len(guides_meta)}</div><div class="stat-label">Plain-English Guides</div></div>
  <div class="stat-card"><div class="stat-val">{len(templates)}</div><div class="stat-label">Starter Kit Templates</div></div>
  <div class="stat-card"><div class="stat-val">{total_links}</div><div class="stat-label">Verified External Links</div></div>
  <div class="stat-card"><div class="stat-val">{total_html_pages}</div><div class="stat-label">Generated HTML Pages</div></div>
</div>

<div class="section-head">
  <div>
    <h2>Flipped-Classroom Instructor Suite</h2>
    <p>Assign the {len(guides_meta)} student guides before class, then run hands-on coaching using these print-ready facilitator docs.</p>
  </div>
</div>

<div class="grid-3">
  {admin_course_cards}
</div>

<div class="section-head">
  <div>
    <h2>48-Hour Pre-Class Quick Checklist</h2>
    <p>Send to participants two days before Lab 1.</p>
  </div>
</div>
<div class="article-card" style="padding: 1.35rem 1.6rem;">
  <ul style="margin:0;">
    <li class="task-item"><span class="task-box">☐</span> Desktop Antigravity App installed &amp; signed in on laptop.</li>
    <li class="task-item"><span class="task-box">☐</span> Personal accounts switched to <strong>Settings → General → Interface Layout → Knowledge Work</strong>.</li>
    <li class="task-item"><span class="task-box">☐</span> Folder created: <code>my-command-desk/</code> with <code>sources/</code> and <code>briefs/</code> subfolders.</li>
    <li class="task-item"><span class="task-box">☐</span> Pre-reading completed: Guides 01–03 (plus 04–06 before Lab 2).</li>
    <li class="task-item"><span class="task-box">☐</span> Sample non-confidential PDFs/notes packed as fallback for IT-restricted work accounts.</li>
  </ul>
</div>

<div class="section-head">
  <div>
    <h2>Backend Tools &amp; Site Maintenance</h2>
    <p>Add a new Markdown file (e.g., <code>guides/07-your-topic.md</code>) and run one command to rebuild everything.</p>
  </div>
</div>

<div class="grid-2">
  <div class="card">
    <div class="card-meta"><span class="pill pill-ok">Active</span><span class="pill">Zero Dependencies</span></div>
    <h3>Static Site Generator</h3>
    <p>Source folders: <code>guides/</code>, <code>course/</code>, <code>starter-kit/</code>. Last built: <code>{build_stamp}</code>.</p>
    <div class="code-wrap" style="margin-top:0.5rem;">
      <div class="code-bar"><span class="code-lang">bash</span><button type="button" class="copy-btn" data-copy-target="next">Copy</button></div>
      <pre><code>python3 build_site.py
python3 -m http.server 8000 -d site</code></pre>
    </div>
  </div>
  <div class="card">
    <div class="card-meta"><span class="pill">Disabled</span><span class="pill">Optional Stub</span></div>
    <h3>AI / Local LLM Integration</h3>
    <p>Standard Admin slot for future AI or local-LLM backends across your projects. Currently <strong>disabled</strong>—this site runs 100% statically with zero API keys, zero tracking, and zero runtime servers required.</p>
    <div class="table-wrap" style="margin:0.5rem 0 0;">
      <table>
        <tbody>
          <tr><th>Endpoint</th><td><code>Not configured</code></td></tr>
          <tr><th>Mode</th><td><code>Static / Off</code></td></tr>
          <tr><th>Student Data Stored</th><td><code>None</code></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
"""
    (SITE_DIR / "admin" / "index.html").write_text(
        make_layout(
            title="Admin & Instructor Hub",
            prefix="../",
            active_nav="admin",
            body_html=admin_body,
        ),
        encoding="utf-8",
    )

    print(f"Built {total_html_pages} HTML pages, {len(guides_meta)} guides, {len(templates)} templates, {total_links} external links into {SITE_DIR}/")


if __name__ == "__main__":
    build_site()
