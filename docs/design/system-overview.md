# Repository and runtime architecture

This is the authoritative overview of what belongs to Scriptorium's educational runtime and what is maintained separately. The [root skill](../../SKILL.md), [command entrypoints](../../skills/), [routing policy](../dispatch/routing-policy.md), and [registries](../dispatch/) define the current educational contract. This overview explains repository boundaries; it does not add authoring permissions or replace those instructions.

## Architecture layers

| Layer | Repository components | Role and current boundary |
|---|---|---|
| **1. Educational skill** | [Root skill](../../SKILL.md), canonical command entrypoints in `skills/`, `core/`, `router.md`, and educational material under `docs/blueprints/`, `docs/procedures/`, and `docs/properties/` | Instruction-driven authoring, routing, curriculum and pedagogical reasoning, source-aware note creation, manual verification, and Obsidian-compatible output. YAML and JSON registries describe routes; they do not execute them. The skill does not require the repository's Python environment or custom executable authoring infrastructure. |
| **2. Platform adapters** | `.skills.json`, `.agents/skills.json`, `.agents/skills/`, `.claude/skills/`, `.gemini/skills/`, and `.github/skills/` | Lightweight discovery and packaging entrypoints that refer agents to canonical skill instructions. They must not independently redefine educational behavior. The README documents supported discovery locations; the presence of adapters alone is not cross-platform behavioral test evidence. |
| **3. Optional host infrastructure** | `host_infrastructure/image_acquisition_mcp/` | A separately maintained executable MCP service for acquiring existing raster images. It is not part of the educational authoring runtime, is not registered by a repository-provided host MCP configuration, and is not referenced by the installed skill entrypoints. Its presence does not mean an installation has the tool or that the skill invokes it. |
| **4. Development infrastructure** | `host_infrastructure/image_acquisition_mcp/tests/` and `integration_probe.py` | Maintainer-side service tests/probes. They are not loaded or executed by note-authoring workflows. |

## Current authoring contract

The educational skill exposes six commands: `/scribe-notes`, `/scribe-ytnotes`, `/scribe-doubt`, `/scribe-quiz`, `/scribe-audit`, and `/scribe-setfolder`. The [router](../../router.md) and [master registry](../dispatch/master-registry.yaml) define M1–M7 and video-note routing, artifact defaults, and presets; the [subject registry](../dispatch/subject-registry.yaml) selects subject and investigation guidance. The [reference index](../README.md) identifies which policies are required or conditional for a task.

For note creation, follow the eight-stage lifecycle in [runtime_pipeline.md](../../core/runtime_pipeline.md). Existing-note Q&A and audits remain read-only, quizzes proceed one question per turn, and `/scribe-setfolder` changes destination settings only. Source permissions, destination authorization, mathematical and pedagogical requirements, the strict Phase III visual media allowlist (verified web raster `PNG`/`JPEG`/`JPG`/`WebP`, supplied raster figures, and native Obsidian `mermaid` diagrams only—prohibiting standalone SVG, locally generated plots/PNGs, script execution, and AI image generation), and manual verification remain governed by the canonical skill and policy documents; optional infrastructure does not override them.

## Image-acquisition status

The MCP service currently exposes `acquire_existing_image` and accepts only the `scriptorium-eval` destination identifier. A host must separately install and configure it, including an approved staging root; this repository does not provide that host registration or connect the tool to a user's configured vault. The service and its integration probe can test the staging workflow, but this is not evidence of an installed-skill integration or an end-to-end note workflow.

The service does not assess image copyright, scientific accuracy, or educational suitability. Its result currently leaves license and creator metadata empty. The educational workflow's source-permission, rights-checking, attribution, and image-inspection requirements still apply independently; the service grants no permission to browse in strict-source mode, write to arbitrary destinations, generate images, or bypass host authorization. Platform support: the service relies on POSIX directory descriptors and advisory file locking (`fcntl.flock`, `os.O_NOFOLLOW`, `os.O_DIRECTORY`, `dir_fd`); Linux/POSIX is supported, and Windows is unsupported and untested.

## Maintainer packaging and CI boundaries

Repository maintenance scripts (`package.json`, `scripts/cli.mjs`, `evaluations/`, and offline `host_infrastructure/image_acquisition_mcp/tests/test_server.py`) are maintainer-side tools wired into `.github/workflows/repository-integrity.yml`. They handle reproducible self-contained skill packaging, cross-agent installation/updating/uninstallation, wrapper synchronization, architectural/behavioral regression validation (`evaluations/` — excluded from packaged distributions), and offline MCP safety tests—never invoked during ordinary educational runtime authoring (`core/authoring_rules.md` `FMT-001` governs authoring instructions). Live Obsidian desktop/mobile UI rendering remains distinct from static syntax inspection and is reported honestly as `unverified` unless explicitly rendered in Obsidian.

## Compatibility limits

The host service tests cover that service only; they do not validate note generation or educational outcomes. Likewise, platform discovery files are present, but no repository-owned cross-platform behavioral test establishes parity. See the [migration history](../specs/migration-notes.md) for historical changes, not as the current component inventory.
