<div align="center">

<img width="100%" src="assets/Banner.png" alt="Scriptorium — The Architecture of Understanding"/>

<br>

<h3>Turn information into knowledge.<br>Turn knowledge into understanding.</h3>

An educational agent skill for generating structured, first-principles<br>
learning notes directly inside your Obsidian vault.

<br>

[![Stars](https://img.shields.io/github/stars/AayushPandey2/notes-skill?style=flat-square&logo=github&color=A78BFA&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/AayushPandey2/notes-skill?style=flat-square&color=A78BFA&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/forks)
[![Release](https://img.shields.io/github/v/release/AayushPandey2/notes-skill?style=flat-square&color=34D399&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/releases)
[![License](https://img.shields.io/github/license/AayushPandey2/notes-skill?style=flat-square&color=34D399&labelColor=18181B)](LICENSE)
[![Node.js](https://img.shields.io/badge/Node.js-18+-339933?style=flat-square&logo=nodedotjs&logoColor=white&labelColor=18181B)](package.json)

<br>

**[Install](#install)** ·
**[How to Use](#how-to-use)** ·
**[Agents](#supported-agents)** ·
**[Docs](#docs)**

<br>

</div>

---

<div align="center">

```mermaid
flowchart LR
    A["Topics · PDFs · Papers · Videos"] --> B(["Scriptorium"])
    B --> C["Theory"]
    B --> D["Experimental Lab"]
    B --> E["Mastery Pack"]

    classDef source fill:#334155,stroke:#64748B,color:#FFFFFF
    classDef engine fill:#6D28D9,stroke:#A78BFA,color:#FFFFFF,stroke-width:2px
    classDef output fill:#064E3B,stroke:#34D399,color:#D1FAE5

    class A source
    class B engine
    class C,D,E output
```

</div>

---

## Install

<img src="https://api.iconify.design/lucide/terminal.svg?color=%238B5CF6" width="18" alt=""/> **One command. Requires Node.js 18+. Zero external dependencies.**

```bash
npx --yes github:AayushPandey2/notes-skill install
```

| Operation | Command |
| :--- | :--- |
| Install (auto-detect agents) | `npx --yes github:AayushPandey2/notes-skill install` |
| Install for all standard agents | `npx --yes github:AayushPandey2/notes-skill install --all` |
| Preview installation | `npx --yes github:AayushPandey2/notes-skill install --dry-run` |
| Update | `npx --yes github:AayushPandey2/notes-skill update` |
| Uninstall | `npx --yes github:AayushPandey2/notes-skill uninstall` |

<details>
<summary><b>Manual &amp; custom path installation</b></summary>

<br>

```bash
git clone https://github.com/AayushPandey2/notes-skill.git
cd notes-skill
npm run skill:install
```

Install to a custom directory:

```bash
# Linux / macOS
npm run skill:install -- --dest "$HOME/.agents/skills"

# Windows PowerShell
npm run skill:install -- --dest "$HOME\.agents\skills"
```

</details>

### Supported Agents

<div align="center">

<table>
<tr>

<td align="center" width="16.66%">
<a href="https://claude.ai">
<img src="https://play-lh.googleusercontent.com/YeFCFSW5LkBVdsEAL_fjzxDxTbhKz31j1uZUfDbSaCeM0t4Bi3SqyHTWzWsUsZnbwjofXhYajitG_gr2_B2xil8=w240-h480" width="48" height="48" alt="Claude"/>
</a>
<br><b>Claude</b>
</td>

<td align="center" width="16.66%">
<a href="https://chatgpt.com">
<img src="https://play-lh.googleusercontent.com/T9J8e9oxxPd600j_KPM4KK2GHfNpUpGBdTy8lHPXBXpOUfGusRuZXj0UMgFNrP8we6LVt9V-AibEgcLootE6VK4=w240-h480" width="48" height="48" alt="ChatGPT"/>
</a>
<br><b>ChatGPT</b>
</td>

<td align="center" width="16.66%">
<a href="https://antigravity.google">
<img src="https://wsrv.nl/?url=antigravity.google/assets/image/brand/antigravity-icon__full-color.png&w=128&h=128&fit=contain&bg=FFFFFF&output=png" width="48" height="48" alt="Antigravity"/>
</a>
<br><b>Antigravity</b>
</td>

<td align="center" width="16.66%">
<a href="https://gemini.google.com">
<img src="https://play-lh.googleusercontent.com/C64IqPWyFoCZzXVxXVl0Y6mliiNlG_sZJsqul-SBvk9ZL0wJHlU0Eho2wvsBHhho0FT5XQtH55RVGerIwXF_MA=w240-h480" width="48" height="48" alt="Gemini"/>
</a>
<br><b>Gemini</b>
</td>

<td align="center" width="16.66%">
<a href="https://opencode.ai">
<img src="https://opencode.ai/brand/files/opencode-avatar-light-1024.png" width="48" height="48" alt="OpenCode"/>
</a>
<br><b>OpenCode</b>
</td>

<td align="center" width="16.66%">
<a href="https://cursor.com">
<img src="https://raw.githubusercontent.com/smithcameronp-dot/cursor-brand-cdn/main/app-icon-25d-dark.png" width="48" height="48" alt="Cursor"/>
</a>
<br><b>Cursor</b>
</td>

</tr>
</table>

</div>

<details>
<summary><b>Full platform matrix</b></summary>

<br>

| Platform | Integration | Validation |
| :--- | :--- | :--- |
| Google Antigravity | Automatic / Workspace | Runtime verified |
| OpenAI Codex CLI | Automatic / Workspace | Static verified |
| Claude Code | Automatic / Workspace | Static verified |
| Gemini CLI | Automatic / Workspace | Static verified |
| GitHub Copilot | Automatic / Workspace | Static verified |
| Cursor / Windsurf / OpenCode | Installer detection | Runtime unverified |
| Claude Desktop / ChatGPT Web | Manual package / instructions | Documented |

</details>

---

## How to Use

<table>
<tr>
<td width="50%" valign="top">

<sub>STEP 01 · SET YOUR VAULT</sub>

```text
/scribe-setfolder ~/Obsidian/Learning
```

</td>
<td width="50%" valign="top">

<sub>STEP 02 · GENERATE NOTES</sub>

```text
/scribe-notes Teach me gradient descent from first principles.
```

</td>
</tr>
</table>

| | Command | What it does |
| :---: | :--- | :--- |
| <img src="https://api.iconify.design/lucide/pen-line.svg?color=%23A78BFA" width="22" alt=""/> | [`/scribe-notes`](skills/scribe-notes/SKILL.md) | Create or revise notes from a topic, PDF, paper, or video transcript |
| <img src="https://api.iconify.design/lucide/folder-cog.svg?color=%2394A3B8" width="22" alt=""/> | [`/scribe-setfolder`](skills/scribe-setfolder/SKILL.md) | Set or inspect your default Obsidian destination (`~/.scriptorium-config.json` or `SCRIPTORIUM_VAULT_PATH`) |

### What You Get

<table>
<tr>
<td width="33%" align="center" valign="top">

<img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="36" alt="Theory"/>

**Theory**

Intuition, derivations, worked examples &amp; limits

</td>
<td width="33%" align="center" valign="top">

<img src="https://api.iconify.design/lucide/flask-conical.svg?color=%2334D399" width="36" alt="Experimental Lab"/>

**Experimental Lab**

Runnable experiments, edge cases &amp; observed output

</td>
<td width="33%" align="center" valign="top">

<img src="https://api.iconify.design/lucide/layers.svg?color=%2360A5FA" width="36" alt="Mastery Pack"/>

**Mastery Pack**

Cheatsheet, recall cards &amp; interview Q&amp;A

</td>
</tr>
</table>

<details>
<summary><b>Prompt examples</b></summary>

<br>

- **Concept:** `/scribe-notes Teach me transformer self-attention from scratch with a numerical example.`
- **PDF / Paper:** `/scribe-notes Convert the attached PDF into study notes using only the supplied source.`
- **Cheat Sheet:** `/scribe-notes Create a NumPy reference for ML engineers with exact syntax and outputs.`
- **Video:** `/scribe-notes <video URL or transcript> Create timestamped notes explaining the concepts.`

</details>

---

## Docs

Plain Obsidian Markdown — LaTeX, callouts, wikilinks, YAML properties, and Mermaid work out of the box with no required plugins.

<table>
<tr>
<td width="50%" valign="top">

### <img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="20" alt=""/> Core &amp; Specs

- [Skill specification](SKILL.md)
- [Documentation index](docs/README.md)
- [Runtime pipeline](core/runtime_pipeline.md)
- [Learning formats](docs/formats/)

</td>
<td width="50%" valign="top">

### <img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="20" alt=""/> Standards &amp; Rules

- [Authoring rules](core/authoring_rules.md)
- [Deny rules](config/deny-rules.json)
- [Procedures](docs/procedures/)
- [Bundle validator](evaluations/validate_bundles.py)

</td>
</tr>
</table>

---

<div align="center">

<img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="36" alt="Scriptorium"/>

<h3>Knowledge, with intention.</h3>

<a href="https://github.com/AayushPandey2/notes-skill">
<img src="https://img.shields.io/badge/Star_Scriptorium-7C3AED?style=for-the-badge&logo=github&logoColor=white" alt="Star Scriptorium"/>
</a>

<br><br>

Created by **[Aayush Pandey](https://github.com/AayushPandey2)** · [MIT License](LICENSE)

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=soft&color=0:17112B,50:302052,100:59409B&height=70&section=footer" alt=""/>

</div>
