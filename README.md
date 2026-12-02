<div align="center">

<sup> O P E N &nbsp; S O U R C E &nbsp; · &nbsp; A G E N T &nbsp; S K I L L </sup>

# S C R I P T O R I U M

### Turn information into understanding.

**Your AI-powered learning companion for Obsidian.**

Transform complex topics, lecture PDFs, research papers and video transcripts<br>
into self-contained notes you can actually learn from.

[![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)](https://obsidian.md/)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-24292f?style=for-the-badge&logo=github&logoColor=white)](SKILL.md)
[![MIT License](https://img.shields.io/badge/License-MIT-0F766E?style=for-the-badge)](LICENSE)

[![Stars](https://img.shields.io/github/stars/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/forks)
[![Last commit](https://img.shields.io/github/last-commit/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/commits/main/)

[**Get started**](#-getting-started) &nbsp;·&nbsp; [Features](#-what-you-can-do) &nbsp;·&nbsp; [Commands](#-commands) &nbsp;·&nbsp; [Examples](#-try-it-yourself)

<br>

| 6 commands | 7 note formats | 12 presets | 21 specialized subjects |
| :---: | :---: | :---: | :---: |

</div>

---

## ✦ A better way to learn

The problem with most AI-generated notes is that they tell you **what to remember**, but rarely teach you **why it matters or how it works**.

Scriptorium is an open-source agent skill designed to change that. Instead of simply compressing information, it guides your AI assistant to explain topics from the foundations, connect ideas, unpack mathematics, develop examples, and organize the result into native Obsidian Markdown.

> **Don't just save what you read. Understand what you save.**

## ✦ What you can do

<table>
<tr>
<td width="50%" valign="top">
<h3>✦ Learn from first principles</h3>
Build textbook-style notes with intuition, prerequisites, mechanisms, mathematical reasoning and common misconceptions.
</td>
<td width="50%" valign="top">
<h3>✦ Turn sources into study material</h3>
Convert lecture PDFs, syllabi, papers and other supplied references into structured notes while respecting the original material.
</td>
</tr>
<tr>
<td valign="top">
<h3>✦ Study video lectures</h3>
Create transcript-grounded notes with clickable timestamps, clear explanations and relevant, permitted educational visuals.
</td>
<td valign="top">
<h3>✦ Understand the mathematics</h3>
Learn the meaning of equations, symbols, assumptions and derivations through worked examples and interpretation.
</td>
</tr>
<tr>
<td valign="top">
<h3>✦ Connect theory and practice</h3>
Explore algorithms, implementation guides, analytical experiments, code examples and practical failure cases without executing educational code.
</td>
<td valign="top">
<h3>✦ Master what you've learned</h3>
Generate practice sets, interview questions, cheat sheets and mock exams, or test yourself with an interactive quiz.
</td>
</tr>
<tr>
<td valign="top">
<h3>✦ Clear your doubts</h3>
Ask questions about your existing notes and receive answers grounded in your own vault, with links to relevant headings.
</td>
<td valign="top">
<h3>✦ Improve existing notes</h3>
Audit notes for missing prerequisites, mathematical errors, incomplete explanations, source issues and presentation problems.
</td>
</tr>
</table>

## ✦ Getting started

Scriptorium's educational authoring skill is instruction-only; installing it requires no separate application, Python environment or Obsidian plugin. This repository also contains optional host infrastructure and maintainer-side evaluation material, which are not required or automatically invoked by the skill. See the [repository architecture overview](docs/design/system-overview.md) for their current status and boundaries.

### 01 — Clone the repository

```bash
git clone https://github.com/AayushPandey2/notes-skill.git
cd notes-skill
```

Open the entire checkout as a workspace in your preferred agent.

| Platform | Installation mechanism | Evidence | Notes |
| :--- | :--- | :--- | :--- |
| Antigravity | Workspace [`.agents/skills/`](.agents/skills/), [`.skills.json`](.skills.json), or `dist/portable/` | `L4` | Verified checkout discovery, retrieval & isolated runtime |
| OpenAI Codex CLI | `dist/codex/` (`.agents/skills/scriptorium/`) or workspace | `L2` | Static package & install verified (`SKILL.md`); live Codex CLI untested |
| Claude Code | `dist/claude/` or [`.claude/skills/`](.claude/skills/) | `L2` | Static skill package verified; live Claude Code CLI untested |
| Gemini CLI | `dist/gemini/` or [`.gemini/skills/`](.gemini/skills/) | `L2` | Static package verified; live Gemini CLI untested |
| GitHub Copilot | `dist/copilot/` or [`.github/skills/`](.github/skills/) | `L2` | Static package verified; live Copilot execution untested |
| Claude Desktop / Cowork | Upload `dist/claude/scriptorium-claude.zip` or `dist/portable/scriptorium-portable.zip` | `L1` | Documented upload only; no dedicated profile or local vault |
| ChatGPT (Web / Custom GPTs / Projects) | Manual import of `SKILL.md` / selected references | `L1` | No native `SKILL.md` directory discovery, dedicated build, or local vault |

Do **not** copy a lone `.agents/skills/scribe-notes/` subfolder out of the checkout—it links back to the repository root.

#### Windows PowerShell (install `scriptorium` + all 6 `/scribe-*` commands for all agents)

```powershell
powershell -ExecutionPolicy Bypass -File tools/install_skills.ps1
```

This installs the self-contained `scriptorium` runtime **and** top-level `scribe-notes`, `scribe-ytnotes`, `scribe-doubt`, `scribe-quiz`, `scribe-audit`, and `scribe-setfolder` entrypoints into `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/skills`, `~/.codex/skills`, and `~/.copilot/skills` so every agent discovers all commands directly. Target specific agents with `-Agents gemini,claude` or uninstall with `-Uninstall`.

#### Cross-platform Python installer (single `scriptorium/` bundle)

```bash
python3 tools/package_skills.py --target all --check
python3 tools/install_skills.py --install --package dist/portable/scriptorium-portable.zip --dest ~/.agents/skills
python3 tools/install_skills.py --update --package dist/portable/scriptorium-portable.zip --dest ~/.agents/skills
python3 tools/install_skills.py --uninstall --dest ~/.agents/skills
```

Repository checkouts expose all 7 skills via [`.skills.json`](.skills.json), [`.agents/skills.json`](.agents/skills.json), and synced adapter directories (`.agents/skills/`, `.claude/skills/`, `.gemini/skills/`, `.github/skills/`). Standalone `scriptorium/` ZIP bundles expose `/scribe-*` definitions inside `skills/`; if your host only discovers top-level skill directories, use `tools/install_skills.ps1` or invoke `scriptorium` by name.

### 02 — Choose your notes folder

```text
/scribe-setfolder /path/to/ObsidianVault/Learning
```

Choose a folder inside your Obsidian vault. On local hosts with persistent home storage, Scriptorium stores this in `~/.scriptorium-config.json` (or honors `SCRIPTORIUM_VAULT_PATH`). Cloud-hosted sessions cannot read local config files and will use an explicit session path or deliver copyable/downloadable Markdown instead.

### 03 — Create your first note

```text
/scribe-notes Teach me gradient descent from first principles.
Include intuition, mathematics, worked examples and practice questions.
```

That's it. Specify your learning level, desired depth or source restrictions in natural language whenever needed.

## ✦ Commands

| Command | Description |
| :--- | :--- |
| [`/scribe-notes`](skills/scribe-notes/SKILL.md) | Create or revise notes, reference sheets, practice sets and implementation guides. |
| [`/scribe-ytnotes`](skills/scribe-ytnotes/SKILL.md) | Turn a video transcript into timestamped study notes. |
| [`/scribe-doubt`](skills/scribe-doubt/SKILL.md) | Answer doubts using existing vault notes. |
| [`/scribe-quiz`](skills/scribe-quiz/SKILL.md) | Practice active recall, one question at a time. |
| [`/scribe-audit`](skills/scribe-audit/SKILL.md) | Review existing notes and identify educational or technical problems. |
| [`/scribe-setfolder`](skills/scribe-setfolder/SKILL.md) | Set or inspect the default destination for notes. |

Doubt, quiz and audit commands leave existing notes unchanged by default. Configuration is stored in `~/.scriptorium-config.json`.

## ✦ One skill. Many ways to study.

| Learning goal | What Scriptorium can produce |
| :--- | :--- |
| Understand a topic deeply | Comprehensive first-principles notes |
| Prepare from lectures or PDFs | Structured, source-ordered study notes |
| Revise quickly | Cheat sheets, formula sheets and syntax references |
| Improve problem-solving | Step-by-step worked solutions |
| Learn to build something | Implementation and algorithm guides |
| Test your knowledge | Flashcards, practice sets and mock exams |
| Connect or compare ideas | Revision packs, comparisons and paper breakdowns |
| Study a video lecture | Transcript-first notes with timestamps |

<details>
<summary><b>Explore all 12 specialized presets</b></summary>

<br>

`Atomic cards` · `Command references` · `Comparison guides` · `Concept maps (text-based)` · `Flashcards` · `Formula sheets` · `Lecture-order notes` · `Mock exams` · `Paper breakdowns` · `Quick summaries` · `Revision packs` · `Syntax references`

</details>

## ✦ Made for your Obsidian vault

<div align="center">

**Your notes. Your knowledge base. Your control.**

</div>

Scriptorium produces native Obsidian Markdown, with support for properties, callouts, internal links, LaTeX mathematics, tables and attributed educational images where appropriate. No Dataview, Templater or custom CSS is required.

For example, a comprehensive learning request may produce a collection like this:

```text
Learning/
└── Gradient Descent/
    ├── Gradient Descent.md
    ├── Gradient Descent - Experimental Lab.md
    └── Gradient Descent - Cheatsheet & Interview Q&A.md
```

| Note | Purpose |
| :--- | :--- |
| **Theory** | Learn the concepts, reasoning, equations and examples. |
| **Experimental lab** | Explore practical behavior through analytical examples and non-executed code. |
| **Cheatsheet & Q&A** | Revise the essentials and practice explaining or applying them. |

Companion notes are conditional, not mandatory. Request a single file whenever you prefer. The layout above is illustrative, not a sample vault included in the repository.

## ✦ Built for curious minds

| Field | Topics |
| :--- | :--- |
| **Artificial intelligence** | Machine learning, deep learning, generative AI |
| **Computer science** | Programming, algorithms, operating systems, computer architecture, numerical computing, information theory |
| **Software engineering** | Full-stack development, databases, networking, DevOps, distributed systems, cybersecurity |
| **Mathematics & science** | Mathematics, statistics, physics, chemistry, biology, electrical engineering |

Other subjects are supported through general educational guidance.

## ✦ Try it yourself

<details open>
<summary><b>✦ Learn a difficult concept</b></summary>

<br>

```text
/scribe-notes Teach me self-attention from scratch.
Explain Q, K and V, tensor shapes, masking and multi-head attention.
Use a numerical example and explain common mistakes.
```

</details>
<details>
<summary><b>✦ Prepare for an exam</b></summary>

<br>

```text
/scribe-notes Create study notes from the attached lecture PDF.
Preserve the original topic order and solve its practice questions.
Use only the supplied material.
```

</details>
<details>
<summary><b>✦ Create a quick reference</b></summary>

<br>

```text
/scribe-notes Create a single-file NumPy cheat sheet for machine learning.
Cover broadcasting, array shapes, indexing and vectorized operations.
Include concise examples and common errors.
```

</details>
<details>
<summary><b>✦ Learn from a video</b></summary>

<br>

```text
/scribe-ytnotes <video URL or transcript>
Create a self-contained study note with clickable timestamps.
Disclose any inaccessible transcript material or un-narrated visuals.
```

</details>
<details>
<summary><b>✦ Ask, practice and improve</b></summary>

<br>

```text
/scribe-doubt Why do neural networks need nonlinear activations?

/scribe-quiz Quiz me on backpropagation, one question at a time.

/scribe-audit Review my linear algebra notes for conceptual gaps.
```

</details>

## ✦ Learning without shortcuts

Scriptorium emphasizes clear explanations, factual and mathematical correctness, source fidelity and manual review before publishing notes. It is designed to disclose missing evidence instead of inventing it, preserve user content, and respect source and vault permissions.

> [!NOTE]
> Scriptorium is an instruction-only skill, not a verified execution or testing engine. Output quality depends on the host model and available tools. It does not execute educational code, generate educational images, watch video frames, or guarantee perfect factual accuracy or live Obsidian rendering. Video notes rely on accessible transcripts; permitted visual material comes from existing sources. To roll back or remove a standalone installation without touching your generated Obsidian notes, run `python3 tools/install_skills.py --uninstall --dest <skills-dir>` (or reinstall an earlier archive with `--update`).

[Read the skill instructions](SKILL.md) · [Explore documentation](docs/README.md) · [Changelog](CHANGELOG.md) · [Manual evaluation protocol](evaluations/benchmark-protocol.md)

## ✦ Contributing

Ideas, bug reports and improvements are welcome. Help make Scriptorium more useful, accurate and accessible for learners across disciplines. Maintainers can run deterministic repository checks (`python3 tools/validate_repository.py`) and offline MCP tests (`uv run pytest -q tests/test_server.py` inside `host_infrastructure/image_acquisition_mcp/`); these tools are never invoked during educational note authoring.

[Report an issue](https://github.com/AayushPandey2/notes-skill/issues/new) · [Submit a pull request](https://github.com/AayushPandey2/notes-skill/pulls) · [License](LICENSE)

---

<div align="center">

### Knowledge worth keeping is knowledge worth understanding.

If Scriptorium helps you learn, consider giving the project a star.

[![Star on GitHub](https://img.shields.io/badge/Star_on_GitHub-7C3AED?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AayushPandey2/notes-skill)

<sub>Made for the endlessly curious. Released under the MIT License.</sub>

</div>
