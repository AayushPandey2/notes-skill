# Changelog

All notable changes to Scriptorium are documented in this file.

### Known Limitations
- **Verified host scope:** Isolated runtime and independent blind educational evaluation were conducted in Antigravity over the portable bundle; live native CLI execution on Codex, Claude Code, Gemini CLI, and GitHub Copilot has not been run.
- **Live Obsidian UI & human learning:** Static Markdown/YAML/heading checks pass, but live Obsidian rendering and human-learner pre/post studies have not been performed.
- **PDF figures:** Multi-page PDF text extraction (`P8-PDF-01`) was verified using `pdftotext`, while unextracted graphical PDF figures require honest limitation disclosures.
- **Optional MCP service:** Relies on POSIX `fcntl.flock` and `dir_fd`; unsupported on native Windows.
