#!/usr/bin/env python3
"""Unified auto-detecting installer, updater, and uninstaller for Scriptorium.

Run with no arguments to auto-detect agent folders (~/.agents, ~/.codex,
~/.claude, ~/.gemini, ~/.copilot, ~/.cursor, ~/.windsurf, ~/.opencode) and
install Scriptorium plus all /scribe-* command entrypoints.

Commands:
    python tools/install.py           Install for all detected agents
    python tools/install.py --update  Pull latest repo changes (if clean git checkout) and update all detected agents
    python tools/install.py --all     Install into all standard agent folders even if not yet created
    python tools/install.py --uninstall Remove Scriptorium from all detected agent folders
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MARKER_NAME = ".scriptorium-installed"
EXCLUDED_SEGMENTS = {
    ".git",
    ".github",
    "tools",
    "host_infrastructure",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    "dist",
}
EXCLUDED_DOC_SUBDIRS = {"design", "specs"}
REPO_ONLY_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\n]*(?:design/|specs/)[^)\n]*)\)")


def _agent_candidates(home: Path) -> list[tuple[str, Path, bool]]:
    """Return (label, skills_dir, exists_hint) for supported agent locations."""
    return [
        ("Antigravity / Universal (.agents)", home / ".agents" / "skills", (home / ".agents").exists()),
        ("OpenAI Codex (.codex)", home / ".codex" / "skills", (home / ".codex").exists()),
        ("Claude Code (.claude)", home / ".claude" / "skills", (home / ".claude").exists()),
        ("Gemini CLI (.gemini)", home / ".gemini" / "skills", (home / ".gemini").exists()),
        (
            "Antigravity (.gemini/antigravity)",
            home / ".gemini" / "antigravity" / "skills",
            (home / ".gemini" / "antigravity").exists(),
        ),
        ("GitHub Copilot (.copilot)", home / ".copilot" / "skills", (home / ".copilot").exists()),
        ("Cursor (.cursor)", home / ".cursor" / "skills", (home / ".cursor").exists()),
        ("Windsurf (.windsurf)", home / ".windsurf" / "skills", (home / ".windsurf").exists()),
        ("OpenCode (.opencode)", home / ".opencode" / "skills", (home / ".opencode").exists()),
    ]


def detect_destinations(home: Path, *, include_all: bool = False, extra_dests: list[Path] | None = None) -> list[Path]:
    """Detect target skills directories for installed agents."""
    if extra_dests:
        return [d.expanduser().resolve() for d in extra_dests]

    candidates = _agent_candidates(home)
    if include_all:
        # Standard core set plus any detected optional agents
        core_labels = {".agents", ".codex", ".claude", ".gemini", ".copilot"}
        selected = [
            skills_dir
            for label, skills_dir, exists in candidates
            if exists or any(tag in label for tag in core_labels)
        ]
    else:
        selected = [
            skills_dir
            for _, skills_dir, exists in candidates
            if exists or (skills_dir / "scriptorium" / MARKER_NAME).is_file()
        ]
        if not selected:
            selected = [home / ".agents" / "skills"]

    deduped: list[Path] = []
    seen: set[Path] = set()
    for path in selected:
        resolved = path.expanduser().resolve()
        if resolved not in seen:
            seen.add(resolved)
            deduped.append(resolved)
    return deduped


def _ensure_no_symlinks(path: Path, stop_at: Path) -> None:
    """Block symlink traversal within the managed destination tree."""
    cur = path
    stop_resolved = stop_at.resolve()
    while True:
        if cur.is_symlink():
            raise RuntimeError(f"Refusing to follow or overwrite symlink: {cur}")
        if cur == stop_at or cur.resolve() == stop_resolved or cur.parent == cur:
            break
        cur = cur.parent


def _atomic_write_bytes(dest: Path, data: bytes, stop_at: Path) -> None:
    _ensure_no_symlinks(dest.parent, stop_at)
    dest.parent.mkdir(parents=True, exist_ok=True)
    _ensure_no_symlinks(dest, stop_at)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp-", dir=str(dest.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, dest)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise


def _read_skill_meta(repo_root: Path) -> dict:
    meta_path = repo_root / ".skills.json"
    if meta_path.is_file():
        return json.loads(meta_path.read_text(encoding="utf-8"))
    return {"name": "scriptorium", "version": "2.1.0-rc.1"}


def _frontmatter_description(skill_md: Path) -> str:
    raw = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", raw, flags=re.DOTALL)
    if not m:
        return ""
    for line in m.group(1).splitlines():
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip()
    return ""


def _collect_runtime_files(repo_root: Path) -> list[str]:
    files: list[str] = []
    for top in ("SKILL.md", "router.md", ".skills.json"):
        if (repo_root / top).is_file():
            files.append(top)
    for dname in ("core", "skills", "docs"):
        dpath = repo_root / dname
        if not dpath.is_dir():
            continue
        for p in sorted(dpath.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(repo_root).as_posix()
            parts = Path(rel).parts
            if any(part in EXCLUDED_SEGMENTS for part in parts):
                continue
            if len(parts) >= 2 and parts[0] == "docs" and parts[1] in EXCLUDED_DOC_SUBDIRS:
                continue
            files.append(rel)
    return sorted(files)


def _remove_managed_dir(target: Path, *, force: bool) -> bool:
    if not target.exists() and not target.is_symlink():
        return False
    if target.is_symlink():
        raise RuntimeError(f"Refusing to remove symlink target: {target}")
    marker = target / MARKER_NAME
    if not marker.is_file() and not force:
        raise RuntimeError(
            f"Refusing to overwrite/remove unmanaged directory '{target}'. Re-run with --force to replace it."
        )
    shutil.rmtree(target)
    return True


def _try_git_pull(repo_root: Path) -> None:
    if not (repo_root / ".git").exists():
        return
    status = subprocess.run(
        ["git", "-C", str(repo_root), "status", "--porcelain"],
        capture_output=True,
        text=True,
    )
    if status.returncode != 0:
        return
    if status.stdout.strip():
        print("[update] Working tree has local changes; skipping git pull and updating agents from local files.")
        return
    pull = subprocess.run(
        ["git", "-C", str(repo_root), "pull", "--ff-only"],
        capture_output=True,
        text=True,
    )
    if pull.returncode == 0:
        msg = pull.stdout.strip() or "Already up to date."
        print(f"[update] git pull: {msg}")
    else:
        print(f"[update] git pull skipped ({pull.stderr.strip() or 'offline/no upstream'}); updating from local files.")


def install_to_dest(repo_root: Path, dest_dir: Path, *, force: bool = False, dry_run: bool = False) -> None:
    meta = _read_skill_meta(repo_root)
    version = str(meta.get("version", "unknown"))
    runtime_files = _collect_runtime_files(repo_root)

    commands = sorted(
        p.name for p in (repo_root / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )

    if dry_run:
        print(f"[dry-run] Would install scriptorium ({version}) + {len(commands)} commands -> {dest_dir}")
        return

    dest_dir.mkdir(parents=True, exist_ok=True)
    scriptorium_root = dest_dir / "scriptorium"
    _remove_managed_dir(scriptorium_root, force=force)
    scriptorium_root.mkdir(parents=True, exist_ok=True)

    for rel in runtime_files:
        src = repo_root / rel
        if rel.endswith(".md"):
            txt = REPO_ONLY_LINK_RE.sub(lambda m: f"{m.group(1)} (repository-only reference)", src.read_text(encoding="utf-8"))
            data = txt.encode("utf-8")
        else:
            data = src.read_bytes()
        _atomic_write_bytes(scriptorium_root / rel, data, scriptorium_root)

    _atomic_write_bytes(
        scriptorium_root / MARKER_NAME,
        json.dumps({"name": "scriptorium", "version": version}, indent=2).encode("utf-8") + b"\n",
        scriptorium_root,
    )

    for cmd in commands:
        cmd_dir = dest_dir / cmd
        _remove_managed_dir(cmd_dir, force=force)
        cmd_dir.mkdir(parents=True, exist_ok=True)
        desc = _frontmatter_description(repo_root / "skills" / cmd / "SKILL.md")
        wrapper = (
            f"---\nname: {cmd}\ndescription: {desc}\n---\n\n"
            f"# {cmd}\n\n"
            f"Read [the complete skill](../scriptorium/skills/{cmd}/SKILL.md) before starting the task. "
            "Follow its instructions and resolve its references from its own location.\n"
        )
        _atomic_write_bytes(cmd_dir / "SKILL.md", wrapper.encode("utf-8"), cmd_dir)
        _atomic_write_bytes(
            cmd_dir / MARKER_NAME,
            json.dumps({"name": cmd, "parent": "scriptorium", "version": version}, indent=2).encode("utf-8") + b"\n",
            cmd_dir,
        )

    print(f"Installed scriptorium ({version}) + {len(commands)} commands ({', '.join(commands)}) -> {dest_dir}")


def uninstall_from_dest(repo_root: Path, dest_dir: Path, *, force: bool = False, dry_run: bool = False) -> None:
    commands = sorted(
        p.name for p in (repo_root / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )
    removed = 0
    for name in ["scriptorium", *commands]:
        target = dest_dir / name
        if not target.exists():
            continue
        if dry_run:
            print(f"[dry-run] Would remove {target}")
            removed += 1
            continue
        if _remove_managed_dir(target, force=force):
            removed += 1
    if not dry_run:
        print(f"Removed {removed} Scriptorium folder(s) from {dest_dir}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Auto-detect AI agent folders and install, update, or uninstall Scriptorium and all /scribe-* commands."
    )
    parser.add_argument("--update", action="store_true", help="Pull latest changes (if clean git checkout) and update all detected agents.")
    parser.add_argument("--uninstall", action="store_true", help="Remove Scriptorium from all detected agent folders.")
    parser.add_argument("--all", action="store_true", help="Install into all standard agent folders even if not yet created.")
    parser.add_argument("--dest", type=Path, action="append", default=None, help="Explicit target skills directory (repeatable).")
    parser.add_argument("--force", action="store_true", help="Overwrite or remove unmanaged existing scriptorium/scribe-* directories.")
    parser.add_argument("--dry-run", action="store_true", help="Show detected agent folders without modifying files.")
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    if not (repo_root / "SKILL.md").is_file() or not (repo_root / "skills").is_dir():
        print("Error: run this script from a Scriptorium repository checkout.", file=sys.stderr)
        return 1

    if args.update and not args.uninstall and not args.dry_run:
        _try_git_pull(repo_root)

    destinations = detect_destinations(Path.home(), include_all=args.all, extra_dests=args.dest)
    print(f"Detected {len(destinations)} agent skills folder(s):")
    for d in destinations:
        print(f"  - {d}")

    for dest in destinations:
        if args.uninstall:
            uninstall_from_dest(repo_root, dest, force=args.force, dry_run=args.dry_run)
        else:
            install_to_dest(repo_root, dest, force=args.force, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
