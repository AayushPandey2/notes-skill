
<div align="center">

<sub>O P E N &nbsp; S O U R C E &nbsp; / &nbsp; A G E N T &nbsp; S K I L L</sub>

# S C R I P T O R I U M

**The art of turning information into understanding.**

An intelligent note-authoring skill for AI agents.<br>
Built for curious minds. Designed for Obsidian.

<br>

[![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?style=flat-square&logo=obsidian&logoColor=white)](https://obsidian.md/)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-18181B?style=flat-square&logo=github&logoColor=white)](SKILL.md)
[![Python](https://img.shields.io/badge/Installer-Python-3776AB?style=flat-square&logo=python&logoColor=white)](tools/install.py)
[![License](https://img.shields.io/badge/License-MIT-10B981?style=flat-square)](LICENSE)

[![Stars](https://img.shields.io/github/stars/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/forks)
[![Last Commit](https://img.shields.io/github/last-commit/AayushPandey2/notes-skill?style=flat-square&color=A78BFA)](https://github.com/AayushPandey2/notes-skill/commits/main/)

<br>

[Overview](#01--overview) ·
[Installation](#03--installation) ·
[Commands](#05--commands) ·
[Architecture](#08--architecture) ·
[Documentation](#09--documentation)

</div>

---

## 01 / Overview

> Information is everywhere. Understanding is engineered.

**Scriptorium** is an open-source educational agent skill that transforms complex concepts, lecture materials, research papers and video transcripts into structured, self-contained learning resources.

Unlike conventional note generators that simply summarize information, Scriptorium focuses on building understanding through intuition, first principles, mathematical reasoning, worked examples and knowledge connections.

The result is not just another document.

It is a personal knowledge system, built around how you learn.

<div align="center">

| Commands | Specialized presets | Subjects | Obsidian native |
| :---: | :---: | :---: | :---: |
| **6** | **12** | **21** | **✓** |

</div>

## 02 / What makes it different

<table>
<tr>
<td width="50%" valign="top">

### ◈ First-principles learning

Understand why something works, not merely what it does. Explore foundations, mechanisms, assumptions and intuition.

</td>
<td width="50%" valign="top">

### ◈ Adaptive intelligence

Adapt note structure, depth, examples and explanations to the learner, subject and learning objective.

</td>
</tr>
<tr>
<td valign="top">

### ◈ Mathematical reasoning

Explore equations, variable definitions, derivations, numerical examples and mathematical interpretations.

</td>
<td valign="top">

### ◈ Source-grounded knowledge

Transform lecture PDFs, research papers, syllabi and transcripts while respecting source fidelity.

</td>
</tr>
<tr>
<td valign="top">

### ◈ Theory meets practice

Connect conceptual knowledge with algorithms, implementation guides, analytical experiments and practical examples.

</td>
<td valign="top">

### ◈ Active learning

Reinforce understanding through quizzes, flashcards, practice questions, interview preparation and revision packs.

</td>
</tr>
<tr>
<td valign="top">

### ◈ Knowledge verification

Review educational completeness, mathematical consistency, source attribution and conceptual accuracy.

</td>
<td valign="top">

### ◈ Obsidian-native output

Create interconnected Markdown notes with LaTeX, callouts, properties, internal links and structured metadata.

</td>
</tr>
</table>

### The learning pipeline

```mermaid
flowchart LR
    A["Input"] --> B["Understand"]
    B --> C["Plan"]
    C --> D["Compose"]
    D --> E["Review"]
    E --> F["Obsidian"]

    style A fill:#27272a,color:#fff,stroke:#71717a
    style B fill:#27272a,color:#fff,stroke:#71717a
    style C fill:#27272a,color:#fff,stroke:#71717a
    style D fill:#27272a,color:#fff,stroke:#71717a
    style E fill:#27272a,color:#fff,stroke:#71717a
    style F fill:#7c3aed,color:#fff,stroke:#a78bfa
```

Every stage is guided by educational policies, subject-specific blueprints and quality contracts.

---

## 03 / Installation

Scriptorium is an instruction-based agent skill, not a standalone application.

The installation utility requires Git and Python 3. No separate Python environment, Obsidian plugin or external Python package is required for the standard skill installation.

### Linux / macOS

Clone the repository and run the installer.

```bash
git clone https://github.com/AayushPandey2/notes-skill.git
cd notes-skill
python3 tools/install.py
```

### Windows / PowerShell

```powershell
git clone https://github.com/AayushPandey2/notes-skill.git
Set-Location notes-skill
py -3 tools/install.py
```

The installer automatically detects supported agent directories and installs Scriptorium together with all six `/scribe-*` commands.

### Installation options

| Operation | Linux / macOS | Windows |
| :--- | :--- | :--- |
| Auto-detect agents | `python3 tools/install.py` | `py -3 tools/install.py` |
| Standard agent folders | `python3 tools/install.py --all` | `py -3 tools/install.py --all` |
| Preview installation | `python3 tools/install.py --dry-run` | `py -3 tools/install.py --dry-run` |
| Update | `python3 tools/install.py --update` | `py -3 tools/install.py --update` |
| Uninstall | `python3 tools/install.py --uninstall` | `py -3 tools/install.py --uninstall` |

<details>
<summary><b>Advanced installation</b></summary>

<br>

Install into a specific agent directory.

**Linux / macOS**

```bash
python3 tools/install.py --dest "$HOME/.agents/skills"
```

**Windows / PowerShell**

```powershell
py -3 tools/install.py --dest "$HOME\.agents\skills"
```

Preview installations without modifying files.

```bash
python3 tools/install.py --all --dry-run
```

Build standalone skill packages.

```bash
python3 tools/package_skills.py --target all --check
```

Windows equivalent:

```powershell
py -3 tools/package_skills.py --target all --check
```

Generated packages are placed under `dist/`.

</details>

### Agent compatibility

| Agent / Platform | Installation | Validation |
| :--- | :--- | :--- |
| Google Antigravity | Automatic / Workspace | Runtime verified |
| OpenAI Codex CLI | Automatic / Workspace | Static verified |
| Claude Code | Automatic / Workspace | Static verified |
| Gemini CLI | Automatic / Workspace | Static verified |
| GitHub Copilot | Automatic / Workspace | Static verified |
| Cursor | Installer detection | Runtime unverified |
| Windsurf | Installer detection | Runtime unverified |
| OpenCode | Installer detection | Runtime unverified |
| Claude Desktop / Cowork | Manual package import | Documented |
| ChatGPT | Manual instructions / References | Documented |

> [!NOTE]
> Installer support does not guarantee that every host supports identical runtime behavior. ChatGPT web sessions require manual import of skill instructions and relevant reference files.

For workspace-based usage, open the entire repository in your preferred agent. Do not extract individual adapter folders without their required references.

---

## 04 / Updating

Keep your installed skills synchronized with the latest repository changes.

### Linux / macOS

Run from your existing repository checkout:

```bash
cd notes-skill
python3 tools/install.py --update
```

### Windows / PowerShell

```powershell
Set-Location notes-skill
py -3 tools/install.py --update
```

The updater:

- Checks the Git working tree.
- Attempts a fast-forward pull when the checkout is clean.
- Detects existing agent installations.
- Refreshes the installed skill and command files.
- Uses the local checkout if pulling is unavailable.

### Manual update

If you prefer managing repository updates yourself:

**Linux / macOS**

```bash
git pull --ff-only
python3 tools/install.py
```

**Windows / PowerShell**

```powershell
git pull --ff-only
py -3 tools/install.py
```

<details>
<summary><b>Uninstall Scriptorium</b></summary>

<br>

**Linux / macOS**

```bash
python3 tools/install.py --uninstall
```

**Windows / PowerShell**

```powershell
py -3 tools/install.py --uninstall
```

This removes managed skill installations without deleting your generated Obsidian notes.

</details>

---

## 05 / Commands

One skill. Six ways to interact with knowledge.

| Command | Purpose |
| :--- | :--- |
| [`/scribe-notes`](skills/scribe-notes/SKILL.md) | Create, expand and revise educational notes. |
| [`/scribe-ytnotes`](skills/scribe-ytnotes/SKILL.md) | Transform accessible video transcripts into timestamped notes. |
| [`/scribe-doubt`](skills/scribe-doubt/SKILL.md) | Resolve doubts using existing vault knowledge. |
| [`/scribe-quiz`](skills/scribe-quiz/SKILL.md) | Test understanding through interactive questions. |
| [`/scribe-audit`](skills/scribe-audit/SKILL.md) | Review notes for educational and technical gaps. |
| [`/scribe-setfolder`](skills/scribe-setfolder/SKILL.md) | Configure the default notes destination. |

### Your first note

**Step 01 — Configure your vault**

```text
/scribe-setfolder /path/to/ObsidianVault/Learning
```

Windows example:

```text
/scribe-setfolder C:\Users\YourName\Documents\Obsidian\Learning
```

**Step 02 — Choose something to learn**

```text
/scribe-notes Teach me gradient descent from first principles.
Include intuition, mathematical derivations, numerical examples
and practical applications.
```

**Step 03 — Explore your knowledge**

```text
/scribe-quiz Test my understanding of gradient descent.
```

On compatible local hosts, configuration is stored in:

```text
~/.scriptorium-config.json
```

An explicit vault path can also be provided using the `SCRIPTORIUM_VAULT_PATH` environment variable.

Cloud-hosted agents without local filesystem access can produce copyable or downloadable Markdown instead.

---

## 06 / A system for every kind of learning

### Note formats

| Format | Designed for |
| :--- | :--- |
| Deep notes | Comprehensive conceptual mastery |
| Study notes | Organized academic learning |
| Quick reference | Rapid lookup and revision |
| Worked solutions | Step-by-step problem-solving |
| Implementation guide | Programming and practical learning |
| Assessment | Testing and evaluating understanding |
| Synthesis and revision | Connecting and revisiting knowledge |
| Video notes | Transcript-based lecture learning |

<details>
<summary><b>Explore specialized presets</b></summary>

<br>

| Preset | Application |
| :--- | :--- |
| Atomic cards | Individual reusable concepts |
| Command reference | Tools and terminal commands |
| Comparison guide | Structured comparisons |
| Concept map | Text-based knowledge relationships |
| Flashcards | Active recall |
| Formula sheet | Mathematical revision |
| Lecture order | Source-ordered learning |
| Mock exam | Examination preparation |
| Paper breakdown | Research paper understanding |
| Quick summary | Condensed explanations |
| Revision pack | Comprehensive revision |
| Syntax reference | Programming language references |

</details>

### Subject coverage

| Domain | Disciplines |
| :--- | :--- |
| **Artificial Intelligence** | Machine Learning, Deep Learning, Generative AI |
| **Computer Science** | Programming, Algorithms, Computer Architecture, Operating Systems |
| **Software Engineering** | Full Stack, Databases, DevOps, Distributed Systems |
| **Computer Systems** | Networking, Cybersecurity, Information Theory |
| **Mathematics** | Mathematics, Statistics, Numerical Computing |
| **Science & Engineering** | Physics, Chemistry, Biology, Electrical Engineering |

Subject-specific blueprints are combined with general teaching principles to support learning beyond these disciplines.

---

## 07 / Learn by doing

<details open>
<summary><b>01 — Understand a complex concept</b></summary>

```text
/scribe-notes Teach me transformer self-attention from scratch.

Explain:
- Query, Key and Value
- Attention score calculation
- Tensor dimensions
- Masking and multi-head attention
- A complete numerical example
```

</details>

<details>
<summary><b>02 — Learn from a PDF</b></summary>

```text
/scribe-notes Transform the attached lecture PDF into study notes.

Preserve the original topic order.
Explain every formula and solve the included questions.
Use only the supplied source material.
```

</details>

<details>
<summary><b>03 — Build a cheat sheet</b></summary>

```text
/scribe-notes Create a NumPy cheat sheet for machine learning.

Include exact syntax, descriptions, examples and outputs.
Organize everything into topic-specific tables.
```

</details>

<details>
<summary><b>04 — Learn from a video</b></summary>

```text
/scribe-ytnotes <video URL or transcript>

Create detailed, timestamped notes.
Explain the concepts rather than simply summarizing them.
Identify any inaccessible source material.
```

</details>

<details>
<summary><b>05 — Prepare for an interview</b></summary>

```text
/scribe-quiz Conduct a machine learning technical interview.

Ask one question at a time.
Evaluate my answers and explain my mistakes.
Increase difficulty based on my performance.
```

</details>

<details>
<summary><b>06 — Improve existing knowledge</b></summary>

```text
/scribe-audit Review my linear algebra notes.

Identify missing prerequisites, conceptual gaps,
mathematical errors and insufficient examples.
```

</details>

### Inside your vault

A comprehensive learning request may produce:

```text
Obsidian Vault/
└── Machine Learning/
    └── Gradient Descent/
        ├── Gradient Descent.md
        ├── Gradient Descent - Experimental Lab.md
        └── Gradient Descent - Cheatsheet & Interview Q&A.md
```

| Artifact | Learning objective |
| :--- | :--- |
| Theory | Understand the underlying concepts and mathematics. |
| Experimental lab | Explore practical behavior through analytical examples. |
| Cheatsheet & Q&A | Revise, recall and prepare for interviews. |

Companion notes are generated when appropriate. Single-file output is also supported.

---

## 08 / Architecture

Scriptorium separates educational reasoning, command behavior, subject knowledge and host-specific integration.

```text
scriptorium/
│
├── SKILL.md                  # Primary agent entry point
├── router.md                 # Request routing
├── .skills.json              # Skill metadata
│
├── core/                     # Educational intelligence
│   ├── authoring_rules.md
│   ├── teaching_core.md
│   ├── runtime_pipeline.md
│   ├── theory_quality_contract.md
│   ├── math_gates.md
│   └── footer_widgets.md
│
├── skills/                   # User-facing commands
│   ├── scribe-notes/
│   ├── scribe-ytnotes/
│   ├── scribe-doubt/
│   ├── scribe-quiz/
│   ├── scribe-audit/
│   └── scribe-setfolder/
│
├── docs/                     # Knowledge and policies
│   ├── blueprints/
│   ├── dispatch/
│   ├── procedures/
│   ├── properties/
│   ├── design/
│   └── specs/
│
├── tools/                    # Repository utilities
│   ├── install.py
│   ├── package_skills.py
│   └── validate_repository.py
│
├── host_infrastructure/      # Optional host capabilities
│
├── .agents/                  # Universal agent adapters
├── .claude/                  # Claude adapters
├── .gemini/                  # Gemini adapters
└── .github/                  # Copilot adapters and CI
```

### Design principles

```mermaid
flowchart TD
    A["Scriptorium"] --> B["Core"]
    A --> C["Commands"]
    A --> D["Blueprints"]
    A --> E["Policies"]

    B --> F["Educational reasoning"]
    C --> G["User interaction"]
    D --> H["Subject intelligence"]
    E --> I["Quality and verification"]

    F --> J["Structured knowledge"]
    G --> J
    H --> J
    I --> J

    style A fill:#7c3aed,color:#fff,stroke:#a78bfa
    style J fill:#7c3aed,color:#fff,stroke:#a78bfa
```

The core authoring skill remains instruction-only. Optional host infrastructure, packaging utilities and repository validation are separate from the educational authoring workflow.

---

## 09 / Documentation

| Resource | Description |
| :--- | :--- |
| [Skill instructions](SKILL.md) | Primary agent behavior and entry point |
| [Documentation index](docs/README.md) | Complete documentation navigation |
| [System overview](docs/design/system-overview.md) | Architecture and design decisions |
| [Runtime pipeline](core/runtime_pipeline.md) | Educational authoring workflow |
| [Teaching core](core/teaching_core.md) | Fundamental teaching principles |
| [Quality contract](core/theory_quality_contract.md) | Educational quality requirements |
| [Blueprints](docs/blueprints/) | Formats, subjects and specialized presets |
| [Procedures](docs/procedures/) | Authoring, review and research policies |
| [Changelog](CHANGELOG.md) | Project changes and evolution |

### Capability boundaries

Scriptorium guides AI agents through educational authoring. Its capabilities depend on the host model, available tools and permissions.

- Educational code is provided for learning, not automatically executed.
- Video notes depend on accessible transcripts.
- Educational visuals depend on permitted existing sources and host capabilities.
- Local vault access requires a compatible host.
- Factual accuracy and rendering quality require appropriate review.

Optional infrastructure is not automatically invoked during note authoring.

---

## 10 / Contributing

Good knowledge systems are built collectively.

Contributions involving educational quality, subject blueprints, documentation, agent compatibility and repository improvements are welcome.

Before submitting changes, run the repository integrity checks:

**Linux / macOS**

```bash
python3 tools/validate_repository.py
```

**Windows / PowerShell**

```powershell
py -3 tools/validate_repository.py
```

[Report an issue](https://github.com/AayushPandey2/notes-skill/issues/new) ·
[Submit a pull request](https://github.com/AayushPandey2/notes-skill/pulls) ·
[MIT License](LICENSE)

---

<div align="center">

<br>

### Learn deeply. Think independently. Remember meaningfully.

<sub>NOT JUST NOTES. A SYSTEM FOR UNDERSTANDING.</sub>

<br>

[![Star Scriptorium](https://img.shields.io/badge/✦_Star_Scriptorium-7C3AED?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AayushPandey2/notes-skill)

<br>

<sub>Designed for the endlessly curious.</sub>

<sub>Created by <a href="https://github.com/AayushPandey2">Aayush Pandey</a> · Open source under the MIT License</sub>

</div>
