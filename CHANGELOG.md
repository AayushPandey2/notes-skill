# Changelog

All notable changes to Scriptorium are documented in this file.

## [2.1.0-rc.1] — Pre-release Candidate

### Added
- Deterministic repository integrity validation (`tools/validate_repository.py`) covering broken Markdown links, heading anchors, duplicate JSON/YAML mapping keys, canonical policy ID references, registry path/role checks, and platform adapter drift.
- Self-contained cross-platform distribution packaging (`tools/package_skills.py`) for `portable`, `codex`, `claude`, `gemini`, and `copilot` profiles, plus ownership-aware install, update, and uninstall tooling (`tools/install_skills.py`).
- Reproducible evaluation infrastructure (`tools/evaluate.py`, `evaluations/cases/cases.yaml`, `evaluations/suites/suites.yaml`, `evaluations/fixtures/`) with deterministic artifact checks (`inspect_artifact`), gate enforcement (`evaluate_gate`), and intra-note `[[#Heading]]` validation.
- Offline CI verification workflow (`.github/workflows/repository-integrity.yml`) with minimal `contents: read` permissions and SHA-pinned GitHub Actions.

### Changed
- Consolidated canonical policy ownership (`docs/dispatch/policy-registry.yaml`, `docs/dispatch/master-registry.yaml`, `core/runtime_pipeline.md`) and folded `knowledge_type_aliases` into `master-registry.yaml`.
- Refined selective context retrieval so compact `M3` formula sheets and read-only commands (`/scribe-doubt`, `/scribe-audit`, `/scribe-setfolder`) avoid loading unrelated comprehensive authoring blueprints, while preserving `M2` sequential closed-fold review.
- Clarified autonomous visual applicability (`docs/procedures/authoring/representations.md`), granular `external_visuals` vs broad browsing separation, and honest limitation disclosure (`accepted_with_disclosed_limitations` vs visual benchmark satisfaction).
- Updated `README.md` with honest host compatibility levels (`L1`–`L4+`), standalone `install_skills.py` behavior, and rollback guidance.

### Fixed
- **Visual acquisition & gate enforcement:** Prevented visually rich `M1` chapters from silently substituting prose tables for web-sourced images when external visual acquisition is permitted and available.
- **Mathematical ordering & fold visibility:** Required visible sign conventions prior to signed worked calculations, visible symbolic constants before numeric substitution, and self-contained open examples without hidden fold-only symbols.
- **Editorial & TOC integrity:** Added `VERIFY-6` checks for unedited internal verification monologues, numerical correction propagation, and exact intra-note `[[#Heading]]` TOC alignment.
- **Standalone `M2` & compact `M3` polish:** Suppressed unrequested companion-omission commentary on standalone `M2` notes and reduced duplicate formula tables on `M3` formula sheets.
- **Validator blind spots:** Fixed inline-code Markdown link false positives, duplicate YAML mapping-key detection, `bundle_members` role checks, canonical policy-ID checks, and unexpected duplicate skill-file detection.

### Security
- Fixed destination symlink overwrite risk in `tools/install_skills.py` by rejecting symlinks on the target root, intermediate directories, and owned paths, and staging updates atomically via temporary files and `os.replace` (single-process local atomicity; concurrent filesystem races between check and replacement are not defended against).
- Verified atomic `O_EXCL | O_NOFOLLOW` temp-file ownership and SSRF/DNS-pinning protections in the optional offline-tested `host_infrastructure/image_acquisition_mcp/server.py` (POSIX-only).

### Known Limitations
- **Verified host scope:** Isolated runtime and independent blind educational evaluation were conducted in Antigravity over the portable bundle; live native CLI execution on Codex, Claude Code, Gemini CLI, and GitHub Copilot has not been run.
- **Live Obsidian UI & human learning:** Static Markdown/YAML/heading checks pass, but live Obsidian rendering and human-learner pre/post studies have not been performed.
- **PDF figures:** Multi-page PDF text extraction (`P8-PDF-01`) was verified using `pdftotext`, while unextracted graphical PDF figures require honest limitation disclosures.
- **Optional MCP service:** Relies on POSIX `fcntl.flock` and `dir_fd`; unsupported on native Windows.
