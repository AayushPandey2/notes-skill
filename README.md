<div align="center">

<img width="100%" src="assets/Banner.png" alt="Scriptorium — The Architecture of Understanding"/>

<br>

<h3>Turn information into knowledge.<br>Turn knowledge into understanding.</h3>

An educational agent skill for creating structured, interconnected<br>
and deeply explained learning resources inside Obsidian.

<br>

[![Stars](https://img.shields.io/github/stars/AayushPandey2/notes-skill?style=flat-square&logo=github&color=A78BFA&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/AayushPandey2/notes-skill?style=flat-square&color=A78BFA&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/forks)
[![License](https://img.shields.io/github/license/AayushPandey2/notes-skill?style=flat-square&color=34D399&labelColor=18181B)](LICENSE)
[![Node.js](https://img.shields.io/badge/Node.js-18+-339933?style=flat-square&logo=nodedotjs&logoColor=white&labelColor=18181B)](package.json)
[![Last Commit](https://img.shields.io/github/last-commit/AayushPandey2/notes-skill?style=flat-square&color=A78BFA&labelColor=18181B)](https://github.com/AayushPandey2/notes-skill/commits/main/)

<br>

**[Get Started](#getting-started)** ·
[Features](#designed-for-understanding) ·
[Commands](#command-palette) ·
[Architecture](#architecture) ·
[Documentation](#documentation)

<br>

</div>

---

## Meet Scriptorium

Most note generators compress information.

**Scriptorium constructs understanding.**

It is an instruction-based educational intelligence layer that
guides AI agents through curriculum discovery, conceptual reasoning,
mathematical explanation, practical investigation and knowledge verification.

Give it a topic, lecture, research paper or accessible video transcript.
Scriptorium organizes the material into a learning experience rather
than simply returning a summary.

<div align="center">

```mermaid
flowchart LR
    A["Topics · PDFs · Papers · Videos"]
    B(["Scriptorium"])
    C["Theory"]
    D["Practical Lab"]
    E["Mastery Pack"]

    A --> B
    B --> C
    B --> D
    B --> E

    classDef source fill:#334155,stroke:#64748B,color:#FFFFFF
    classDef engine fill:#6D28D9,stroke:#A78BFA,color:#FFFFFF,stroke-width:2px
    classDef output fill:#064E3B,stroke:#34D399,color:#D1FAE5

    class A source
    class B engine
    class C,D,E output
```

| Public Commands | Learning Formats | Specialized Presets | Subject Blueprints |
| :---: | :---: | :---: | :---: |
| **6** | **8** | **12** | **21** |

</div>

---

## Getting Started

<img src="https://api.iconify.design/lucide/terminal.svg?color=%238B5CF6" width="18" alt=""/> **One command. Your existing agent.**

Requires Node.js 18 or later. No external npm dependencies,
mandatory Obsidian plugins or separate application.

```bash
npx --yes github:AayushPandey2/notes-skill install
```

Works on Linux, macOS and Windows PowerShell.

The installer detects supported agent directories and installs
Scriptorium alongside its six public commands.

### Installation options

| Operation | Command |
| :--- | :--- |
| Install | `npx --yes github:AayushPandey2/notes-skill install` |
| Install for all standard agents | `npx --yes github:AayushPandey2/notes-skill install --all` |
| Preview installation | `npx --yes github:AayushPandey2/notes-skill install --dry-run` |
| Update | `npx --yes github:AayushPandey2/notes-skill update` |
| Uninstall | `npx --yes github:AayushPandey2/notes-skill uninstall` |

<details>
<summary><b>Manual installation</b></summary>

<br>

```bash
git clone https://github.com/AayushPandey2/notes-skill.git
cd notes-skill
npm run skill:install
```

Install into all standard agent directories:

```bash
npm run skill:install:all
```

Update an existing installation:

```bash
npm run skill:update
```

Alternatively, update the repository manually:

```bash
git pull --ff-only
npm run skill:install
```

</details>

<details>
<summary><b>Custom installation paths</b></summary>

<br>

**Linux / macOS**

```bash
npm run skill:install -- --dest "$HOME/.agents/skills"
```

**Windows / PowerShell**

```powershell
npm run skill:install -- --dest "$HOME\.agents\skills"
```

</details>

<details>
<summary><b>Developer and maintenance commands</b></summary>

<br>

```bash
# Preview installation
npm run skill:dry-run

# Preview all standard destinations
npm run skill:install:all -- --dry-run

# Synchronize agent adapters
npm run sync-adapters

# Build and verify distribution packages
npm run skill:package

# Remove managed installations
npm run skill:uninstall
```

Uninstalling Scriptorium does not delete your generated learning notes.

</details>

### Built for your favorite agents

<div align="center">

<table>
<tr>

<td align="center" width="16.66%">
<a href="https://claude.ai">
<img src="https://play-lh.googleusercontent.com/YeFCFSW5LkBVdsEAL_fjzxDxTbhKz31j1uZUfDbSaCeM0t4Bi3SqyHTWzWsUsZnbwjofXhYajitG_gr2_B2xil8=w240-h480" width="56" height="56" alt="Claude"/>
</a>
<br><br>
<b>Claude</b>
</td>

<td align="center" width="16.66%">
<a href="https://chatgpt.com">
<img src="https://play-lh.googleusercontent.com/T9J8e9oxxPd600j_KPM4KK2GHfNpUpGBdTy8lHPXBXpOUfGusRuZXj0UMgFNrP8we6LVt9V-AibEgcLootE6VK4=w240-h480" width="56" height="56" alt="ChatGPT"/>
</a>
<br><br>
<b>ChatGPT</b>
</td>

<td align="center" width="16.66%">
<a href="https://antigravity.google">
<img src="https://wsrv.nl/?url=antigravity.google/assets/image/brand/antigravity-icon__full-color.png&w=128&h=128&fit=contain&bg=FFFFFF&output=png" width="56" height="56" alt="Antigravity"/>
</a>
<br><br>
<b>Antigravity</b>
</td>

<td align="center" width="16.66%">
<a href="https://gemini.google.com">
<img src="https://play-lh.googleusercontent.com/C64IqPWyFoCZzXVxXVl0Y6mliiNlG_sZJsqul-SBvk9ZL0wJHlU0Eho2wvsBHhho0FT5XQtH55RVGerIwXF_MA=w240-h480" width="56" height="56" alt="Gemini"/>
</a>
<br><br>
<b>Gemini</b>
</td>

<td align="center" width="16.66%">
<a href="https://opencode.ai">
<img src="https://opencode.ai/brand/files/opencode-avatar-light-1024.png" width="56" height="56" alt="OpenCode"/>
</a>
<br><br>
<b>OpenCode</b>
</td>

<td align="center" width="16.66%">
<a href="https://cursor.com">
<img src="https://raw.githubusercontent.com/smithcameronp-dot/cursor-brand-cdn/main/app-icon-25d-dark.png" width="56" height="56" alt="Cursor"/>
</a>
<br><br>
<b>Cursor</b>
</td>

</tr>
</table>

<sub>Six agents. One unified learning experience.</sub>

</div>

<sub>Six agents. One unified learning experience.</sub>

</div>

<sub>One educational system. Multiple agent environments.</sub>

</div>

<details>
<summary><b>Complete compatibility matrix</b></summary>

<br>

| Platform | Integration | Validation |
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
| ChatGPT | Manual instructions | Documented |

Installation support does not imply identical runtime capabilities
across all agents.

ChatGPT web requires manual import of the skill instructions and
relevant reference files. Hosts without local filesystem access
can deliver Markdown directly.

</details>

---

## Designed for Understanding

<table>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/brain-circuit.svg?color=%238B5CF6" width="32" alt=""/>

### First-Principles Learning

Understand the motivation, underlying mechanisms and intuition
behind a concept before introducing advanced abstractions.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/sigma.svg?color=%238B5CF6" width="32" alt=""/>

### Mathematical Intelligence

Detailed derivations, defined variables, meaningful equations,
numerical examples and mathematical interpretations.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/flask-conical.svg?color=%2334D399" width="32" alt=""/>

### Practical Exploration

Connect theory with implementation, analytical experiments,
real-world applications and expected behavior.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/network.svg?color=%2360A5FA" width="32" alt=""/>

### Connected Knowledge

Organized topics, concept dependencies, Obsidian wikilinks,
metadata and reusable knowledge structures.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/scan-text.svg?color=%23F59E0B" width="32" alt=""/>

### Source-Aware Authoring

Respect the boundaries of supplied PDFs, research papers,
lecture materials and explicit research permissions.

</td>
<td width="50%" valign="top">

<img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="32" alt=""/>

### Quality by Design

Review conceptual completeness, mathematical reasoning,
source fidelity and editorial consistency before finalization.

</td>
</tr>
</table>

---

## The Learning Experience

<div align="center">

<h3>One topic. Three complementary perspectives.</h3>

<p>Understand the theory. Explore its behavior. Retain the knowledge.</p>

</div>

<table>
<tr>
<td width="33%" align="center" valign="top">

<br>

<img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="48" alt="Theory"/>

### Theory

<sub>UNDERSTAND</sub>

<br>

Conceptual foundations<br>
Mathematical derivations<br>
First-principles reasoning<br>
Worked examples<br>
Assumptions and limitations

<br>

</td>
<td width="33%" align="center" valign="top">

<br>

<img src="https://api.iconify.design/lucide/flask-conical.svg?color=%2334D399" width="48" alt="Experimental Lab"/>

### Experimental Lab

<sub>EXPLORE</sub>

<br>

Analytical investigations<br>
Implementation examples<br>
Practical applications<br>
Expected behavior<br>
Result interpretation

<br>

</td>
<td width="33%" align="center" valign="top">

<br>

<img src="https://api.iconify.design/lucide/layers.svg?color=%2360A5FA" width="48" alt="Mastery Pack"/>

### Mastery Pack

<sub>RETAIN</sub>

<br>

Cheat sheets<br>
Formula references<br>
Interview questions<br>
Active recall<br>
Common misconceptions

<br>

</td>
</tr>
</table>

### From a single request to a learning system

```mermaid
flowchart TD
    A(["Teach me Logistic Regression"])
    A --> B["Resolve learning objective"]
    B --> C["Build learning plan"]

    C --> D["Theory"]
    C --> E["Experimental Lab"]
    C --> F["Cheatsheet and Interview Q&A"]

    D --> G["Conceptual mastery"]
    E --> H["Practical understanding"]
    F --> I["Recall and assessment"]

    G --> J(["Obsidian Vault"])
    H --> J
    I --> J

    classDef input fill:#6D28D9,stroke:#A78BFA,color:#FFFFFF
    classDef theory fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF
    classDef lab fill:#064E3B,stroke:#34D399,color:#FFFFFF
    classDef mastery fill:#1E3A8A,stroke:#60A5FA,color:#FFFFFF
    classDef neutral fill:#27272A,stroke:#71717A,color:#FFFFFF

    class A,J input
    class B,C neutral
    class D,G theory
    class E,H lab
    class F,I mastery
```

### Inside your Obsidian vault

| File | Purpose |
| :--- | :--- |
| <img src="https://api.iconify.design/lucide/file-text.svg?color=%23A78BFA" width="16" alt=""/> `Logistic Regression.md` | Complete conceptual and mathematical foundations |
| <img src="https://api.iconify.design/lucide/flask-conical.svg?color=%2334D399" width="16" alt=""/> `Logistic Regression - Experimental Lab.md` | Practical and analytical investigation |
| <img src="https://api.iconify.design/lucide/notebook-pen.svg?color=%2360A5FA" width="16" alt=""/> `Logistic Regression - Cheatsheet & Interview Q&A.md` | Revision, assessment and active recall |

Comprehensive learning requests can produce all three artifacts. Experimental Labs are included only for meaningful practical objectives; conceptual-only humanities topics keep analytical exercises in the assessment companion. Question counts and solution depth adapt to topic coverage and examination demand.
Single-file output and explicitly selected artifacts are also supported.

---

## Command Palette

Six specialized commands for every stage of learning.

| | Command | Description |
| :---: | :--- | :--- |
| <img src="https://api.iconify.design/lucide/pen-line.svg?color=%23A78BFA" width="24" alt=""/> | [`/scribe-notes`](skills/scribe-notes/SKILL.md) | Create, expand and revise educational notes |
| <img src="https://api.iconify.design/lucide/play-circle.svg?color=%23F87171" width="24" alt=""/> | [`/scribe-ytnotes`](skills/scribe-ytnotes/SKILL.md) | Convert accessible video transcripts into timestamped notes |
| <img src="https://api.iconify.design/lucide/message-circle-question.svg?color=%2360A5FA" width="24" alt=""/> | [`/scribe-doubt`](skills/scribe-doubt/SKILL.md) | Resolve doubts using existing vault knowledge |
| <img src="https://api.iconify.design/lucide/graduation-cap.svg?color=%23FBBF24" width="24" alt=""/> | [`/scribe-quiz`](skills/scribe-quiz/SKILL.md) | Evaluate understanding through interactive questions |
| <img src="https://api.iconify.design/lucide/clipboard-check.svg?color=%2334D399" width="24" alt=""/> | [`/scribe-audit`](skills/scribe-audit/SKILL.md) | Inspect notes for educational and technical deficiencies |
| <img src="https://api.iconify.design/lucide/folder-cog.svg?color=%2394A3B8" width="24" alt=""/> | [`/scribe-setfolder`](skills/scribe-setfolder/SKILL.md) | Configure the default learning destination |

### Your first session

<table>
<tr>
<td width="50%" valign="top">

<sub>STEP 01</sub>

**Configure your vault**

```text
/scribe-setfolder ~/Obsidian/Learning
```

</td>
<td width="50%" valign="top">

<sub>STEP 02</sub>

**Learn something new**

```text
/scribe-notes Teach me gradient
descent from first principles.
```

</td>
</tr>
<tr>
<td valign="top">

<sub>STEP 03</sub>

**Resolve your doubts**

```text
/scribe-doubt Why does learning
rate affect convergence?
```

</td>
<td valign="top">

<sub>STEP 04</sub>

**Test your understanding**

```text
/scribe-quiz Test my understanding
of gradient descent.
```

</td>
</tr>
</table>

<details>
<summary><b>Vault configuration and Windows paths</b></summary>

<br>

Windows example:

```text
/scribe-setfolder C:\Users\YourName\Documents\Obsidian\Learning
```

On compatible local hosts, configuration is stored in:

```text
~/.scriptorium-config.json
```

A vault destination can also be supplied through the
`SCRIPTORIUM_VAULT_PATH` environment variable.

</details>

---

## A Format for Every Learning Goal

Scriptorium resolves the learning objective before selecting
the appropriate educational structure.

| Format | Designed for |
| :--- | :--- |
| <img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="18" alt=""/> **Deep Notes** | Comprehensive conceptual understanding |
| <img src="https://api.iconify.design/lucide/notebook.svg?color=%23A78BFA" width="18" alt=""/> **Study Notes** | Structured academic learning |
| <img src="https://api.iconify.design/lucide/zap.svg?color=%23FBBF24" width="18" alt=""/> **Quick Reference** | Rapid lookup and revision |
| <img src="https://api.iconify.design/lucide/calculator.svg?color=%2360A5FA" width="18" alt=""/> **Worked Solutions** | Step-by-step problem solving |
| <img src="https://api.iconify.design/lucide/code-xml.svg?color=%2334D399" width="18" alt=""/> **Implementation Guide** | Technical and practical learning |
| <img src="https://api.iconify.design/lucide/list-checks.svg?color=%23FBBF24" width="18" alt=""/> **Assessment** | Testing conceptual understanding |
| <img src="https://api.iconify.design/lucide/git-merge.svg?color=%23A78BFA" width="18" alt=""/> **Synthesis & Revision** | Connecting and revisiting knowledge |
| <img src="https://api.iconify.design/lucide/video.svg?color=%23F87171" width="18" alt=""/> **Video Notes** | Transcript-grounded learning |

<details>
<summary><b>Explore all 12 specialized presets</b></summary>

<br>

| Category | Presets |
| :--- | :--- |
| Reference | Formula Sheet, Syntax Reference, Command Reference, Atomic Card |
| Assessment | Flashcards, Mock Exam |
| Synthesis | Comparison Guide, Concept Map, Quick Summary, Revision Pack, Paper Breakdown |
| Academic | Lecture Order |

</details>

### Subject intelligence

<table>
<tr>
<td align="center" width="33%" valign="top">

<br>
<img src="https://api.iconify.design/lucide/brain.svg?color=%23A78BFA" width="36" alt=""/>
<br>

**Artificial Intelligence**

Machine Learning<br>
Deep Learning<br>
Generative AI

<br>

</td>
<td align="center" width="33%" valign="top">

<br>
<img src="https://api.iconify.design/lucide/code-xml.svg?color=%2360A5FA" width="36" alt=""/>
<br>

**Computer Science**

Programming<br>
Algorithms<br>
Operating Systems<br>
Computer Architecture

<br>

</td>
<td align="center" width="33%" valign="top">

<br>
<img src="https://api.iconify.design/lucide/blocks.svg?color=%2334D399" width="36" alt=""/>
<br>

**Software Engineering**

Full Stack<br>
Databases<br>
DevOps<br>
Distributed Systems

<br>

</td>
</tr>
<tr>
<td align="center" valign="top">

<br>
<img src="https://api.iconify.design/lucide/sigma.svg?color=%23FBBF24" width="36" alt=""/>
<br>

**Mathematics**

Mathematics<br>
Statistics<br>
Numerical Computing

<br>

</td>
<td align="center" valign="top">

<br>
<img src="https://api.iconify.design/lucide/server.svg?color=%23F87171" width="36" alt=""/>
<br>

**Computer Systems**

Networking<br>
Cybersecurity<br>
Information Theory

<br>

</td>
<td align="center" valign="top">

<br>
<img src="https://api.iconify.design/lucide/atom.svg?color=%232DD4BF" width="36" alt=""/>
<br>

**Science & Engineering**

Physics<br>
Chemistry<br>
Biology<br>
Electrical Engineering

<br>

</td>
</tr>
</table>

---

## Explore the Possibilities

<details open>
<summary>
<img src="https://api.iconify.design/lucide/brain-circuit.svg?color=%23A78BFA" width="18" alt=""/>
<b>Master a complex AI concept</b>
</summary>

<br>

```text
/scribe-notes Teach me transformer self-attention from scratch.

Build conceptual intuition before introducing mathematics.

Explain Query, Key and Value, attention scores,
tensor dimensions, masking and multi-head attention.

Include a complete numerical example and explain
the purpose of every mathematical operation.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/file-text.svg?color=%23F87171" width="18" alt=""/>
<b>Transform lecture PDFs into learning notes</b>
</summary>

<br>

```text
/scribe-notes Convert the attached PDF into study notes.

Preserve the original topic sequence.
Explain every important concept and equation.
Solve the included problems step by step.

Use only the supplied source material.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/microscope.svg?color=%2334D399" width="18" alt=""/>
<b>Understand a research paper</b>
</summary>

<br>

```text
/scribe-notes Break down the attached research paper.

Explain the motivation, methodology, architecture,
mathematical foundations, experiments and results.

Discuss assumptions and limitations.
Distinguish the authors' claims from supplementary explanations.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/code-xml.svg?color=%2360A5FA" width="18" alt=""/>
<b>Build an engineering cheat sheet</b>
</summary>

<br>

```text
/scribe-notes Create a comprehensive NumPy reference
for machine learning engineers.

Organize functions by purpose.

Include exact syntax, descriptions, examples
and expected outputs.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/youtube.svg?color=%23EF4444" width="18" alt=""/>
<b>Learn from a video lecture</b>
</summary>

<br>

```text
/scribe-ytnotes <video URL or transcript>

Create detailed timestamped notes.

Explain the underlying concepts and mathematical reasoning
instead of simply summarizing the transcript.

Identify any inaccessible source material.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/graduation-cap.svg?color=%23FBBF24" width="18" alt=""/>
<b>Prepare for technical interviews</b>
</summary>

<br>

```text
/scribe-quiz Conduct a technical machine learning interview.

Use my existing vault notes.
Ask one question at a time.
Evaluate my conceptual understanding and reasoning.
Explain my mistakes before continuing.
```

</details>

<details>
<summary>
<img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="18" alt=""/>
<b>Audit and improve existing knowledge</b>
</summary>

<br>

```text
/scribe-audit Review my linear algebra notes.

Inspect:
- Conceptual completeness
- Mathematical correctness
- Missing prerequisites
- Quality of explanations
- Worked examples
- Source integrity
- Formatting consistency
```

</details>

---

## Architecture

<div align="center">

<img src="https://api.iconify.design/lucide/workflow.svg?color=%238B5CF6" width="42" alt="Architecture"/>

<h3>Modular intelligence, not monolithic prompting.</h3>

Scriptorium separates educational reasoning, routing, specialized<br>
knowledge and quality assurance into independent instruction layers.

</div>

### System overview

```mermaid
flowchart TD
    U(["User Request"])
    U --> R["Intent Router"]

    R --> A["Authoring Commands"]
    R --> B["Vault Study Commands"]
    R --> C["Configuration"]

    A --> D["Educational Core"]
    D --> E["Format Blueprints"]
    D --> F["Subject Blueprints"]
    D --> G["Source Policies"]

    E --> H["Authoring Pipeline"]
    F --> H
    G --> H

    H --> I["Quality and Verification"]
    I --> J(["Learning Artifacts"])

    B --> K["Vault Knowledge"]
    K --> L(["Answers · Quizzes · Audits"])

    C --> M(["Destination Configuration"])

    classDef entry fill:#6D28D9,stroke:#A78BFA,color:#FFFFFF
    classDef core fill:#312E81,stroke:#818CF8,color:#FFFFFF
    classDef policy fill:#334155,stroke:#94A3B8,color:#FFFFFF
    classDef quality fill:#064E3B,stroke:#34D399,color:#FFFFFF

    class U,R entry
    class A,B,C,D,H core
    class E,F,G,K policy
    class I,J,L,M quality
```

### The eight-stage authoring lifecycle

```mermaid
flowchart TB
    subgraph P["01 — Planning"]
        A["Resolve learning intent"] --> B["Discover curriculum"]
        B --> C["Establish concept dependencies"]
        C --> D["Plan representations and examples"]
    end

    subgraph W["02 — Authoring"]
        E["Compose learning units"]
    end

    subgraph Q["03 — Quality Assurance"]
        F["Review from a learner perspective"]
        F --> G["Verify correctness"]
        G --> H["Bounded repair and finalization"]
    end

    D --> E
    E --> F
    H --> O(["Deliver learning artifacts"])

    classDef planning fill:#312E81,stroke:#818CF8,color:#FFFFFF
    classDef writing fill:#6D28D9,stroke:#A78BFA,color:#FFFFFF
    classDef review fill:#064E3B,stroke:#34D399,color:#FFFFFF

    class A,B,C,D planning
    class E writing
    class F,G,H,O review
```

[Explore the complete runtime pipeline →](core/runtime_pipeline.md)

### Repository anatomy

| Layer | Responsibility |
| :--- | :--- |
| <img src="https://api.iconify.design/lucide/file-code.svg?color=%23A78BFA" width="18" alt=""/> [`SKILL.md`](SKILL.md) | Central agent specification and governance |
| <img src="https://api.iconify.design/lucide/route.svg?color=%2360A5FA" width="18" alt=""/> [`router.md`](router.md) | Learning intent resolution |
| <img src="https://api.iconify.design/lucide/brain.svg?color=%23A78BFA" width="18" alt=""/> [`core/`](core/) | Educational intelligence and quality contracts |
| <img src="https://api.iconify.design/lucide/terminal.svg?color=%2334D399" width="18" alt=""/> [`skills/`](skills/) | Independent public command entrypoints |
| <img src="https://api.iconify.design/lucide/library-big.svg?color=%23FBBF24" width="18" alt=""/> [`docs/formats/`](docs/formats/) | Modular learning format specifications |
| <img src="https://api.iconify.design/lucide/git-branch.svg?color=%2360A5FA" width="18" alt=""/> [`docs/dispatch/`](docs/dispatch/) | Routing registries and policy ownership |
| <img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="18" alt=""/> [`docs/procedures/`](docs/procedures/) | Sourcing, review, destination, and linking policies |
| <img src="https://api.iconify.design/lucide/tags.svg?color=%23A78BFA" width="18" alt=""/> [`docs/properties/`](docs/properties/) | Obsidian metadata and taxonomy |
| <img src="https://api.iconify.design/lucide/ban.svg?color=%23F87171" width="18" alt=""/> [`config/deny-rules.json`](config/deny-rules.json) | Deterministic visual and plugin bans |
| <img src="https://api.iconify.design/lucide/package.svg?color=%23F59E0B" width="18" alt=""/> [`scripts/`](scripts/) | Installation and distribution |
| <img src="https://api.iconify.design/lucide/server.svg?color=%2394A3B8" width="18" alt=""/> [`host_infrastructure/`](host_infrastructure/) | Optional host capabilities |

---

## Quality Is a Contract

Scriptorium follows a deterministic policy hierarchy.
Presentation is never allowed to override correctness or
essential educational understanding.

```mermaid
flowchart TD
    A["01 · Safety and Authorization"]
    B["02 · User Requirements and Source Permissions"]
    C["03 · Factual and Mathematical Correctness"]
    D["04 · Essential Educational Understanding"]
    E["05 · Learning Format and Scope"]
    F["06 · Discipline Requirements"]
    G["07 · Presentation and Style"]

    A --> B --> C --> D --> E --> F --> G

    classDef critical fill:#7F1D1D,stroke:#F87171,color:#FFFFFF
    classDef education fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF
    classDef presentation fill:#334155,stroke:#94A3B8,color:#FFFFFF

    class A,B critical
    class C,D education
    class E,F,G presentation
```

<table>
<tr>
<td align="center" width="25%">

<img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="30" alt=""/>

**Correctness**

</td>
<td align="center" width="25%">

<img src="https://api.iconify.design/lucide/book-open-check.svg?color=%23A78BFA" width="30" alt=""/>

**Completeness**

</td>
<td align="center" width="25%">

<img src="https://api.iconify.design/lucide/fingerprint.svg?color=%2360A5FA" width="30" alt=""/>

**Source Fidelity**

</td>
<td align="center" width="25%">

<img src="https://api.iconify.design/lucide/scan-eye.svg?color=%23FBBF24" width="30" alt=""/>

**Transparency**

</td>
</tr>
</table>

---

## Native to Obsidian

<div align="center">

<img src="https://cdn.simpleicons.org/obsidian/8B5CF6" width="60" alt="Obsidian"/>

<h3>Your knowledge. Your vault. Your control.</h3>

</div>

| Capability | Native support |
| :--- | :---: |
| Markdown formatting | ✓ |
| LaTeX mathematical notation | ✓ |
| Obsidian callouts | ✓ |
| Wikilinks and knowledge connections | ✓ |
| YAML properties and metadata | ✓ |
| Educational image embeds | ✓ |
| Topic hierarchies and organization | ✓ |
| Light and dark theme compatibility by design | ✓ |
| Mandatory custom CSS | Not required |
| Mandatory third-party plugins | Not required |

> [!IMPORTANT]
> Scriptorium is an instruction-based agent skill, not an execution engine.
>
> Educational code is not executed during authoring. Educational visuals
> must come from permitted existing sources. Video notes require accessible
> transcripts, and local vault access depends on host permissions.
>
> Static inspection does not guarantee live Obsidian rendering.
> Optional repository maintenance infrastructure is separate from
> ordinary educational authoring.

---

## Documentation

<table>
<tr>
<td width="50%" valign="top">

### <img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="22" alt=""/> Foundations

- [Skill specification](SKILL.md)
- [Documentation index](docs/README.md)
- [Runtime pipeline](core/runtime_pipeline.md)
- [Teaching core](core/teaching_core.md)
- [Adaptive focus](core/adaptive-focus.md)

</td>
<td width="50%" valign="top">

### <img src="https://api.iconify.design/lucide/shield-check.svg?color=%2334D399" width="22" alt=""/> Quality & Standards

- [Authoring rules](core/authoring_rules.md)
- [Mathematical gates](core/math_gates.md)
- [Visuals policy](core/visuals.md)
- [Review and audit contract](docs/procedures/review.md)
- [Deny rules](config/deny-rules.json)

</td>
</tr>
<tr>
<td valign="top">

### <img src="https://api.iconify.design/lucide/layers.svg?color=%2360A5FA" width="22" alt=""/> Learning Intelligence

- [Learning formats](docs/formats/)
- [Domain overlays](docs/overlays/)
- [Procedures](docs/procedures/)
- [Properties policy](docs/properties/properties-policy.md)

</td>
<td valign="top">

### <img src="https://api.iconify.design/lucide/settings.svg?color=%23FBBF24" width="22" alt=""/> Development

- [Policy registry](docs/dispatch/policy-registry.yaml)
- [Master registry](docs/dispatch/master-registry.yaml)
- [Bundle validator](evaluations/validate_bundles.py)
- [Changelog](CHANGELOG.md)

</td>
</tr>
</table>

---

## Contributing

Scriptorium is an evolving educational system.

Contributions that improve educational quality, mathematical accuracy,
subject intelligence, documentation and agent compatibility are welcome.

```bash
npm run sync-adapters
npm run skill:package
```

<div align="center">

[![Issues](https://img.shields.io/badge/Report_an_Issue-18181B?style=for-the-badge&logo=github&logoColor=A78BFA)](https://github.com/AayushPandey2/notes-skill/issues)
[![Contribute](https://img.shields.io/badge/Contribute-18181B?style=for-the-badge&logo=git&logoColor=F05032)](https://github.com/AayushPandey2/notes-skill/pulls)
[![License](https://img.shields.io/badge/MIT_License-18181B?style=for-the-badge&logo=opensourceinitiative&logoColor=34D399)](LICENSE)

</div>

---

<div align="center">

<br>

<img src="https://api.iconify.design/lucide/book-open.svg?color=%23A78BFA" width="42" alt="Scriptorium"/>

<h2>Knowledge, with intention.</h2>

Learn deeply. Think independently. Understand meaningfully.

<br>

<a href="https://github.com/AayushPandey2/notes-skill">
<img src="https://img.shields.io/badge/Star_Scriptorium-7C3AED?style=for-the-badge&logo=github&logoColor=white" alt="Star Scriptorium"/>
</a>

<br><br>

Created by **[Aayush Pandey](https://github.com/AayushPandey2)**

<sub>Open source · MIT License · Built for curious minds.</sub>

<br><br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=soft&color=0:17112B,50:302052,100:59409B&height=70&section=footer" alt=""/>

</div>
