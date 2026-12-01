#!/usr/bin/env python3
"""Deterministic maintainer-side skill package builder and verifier for Scriptorium."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_repository as vr  # noqa: E402

FIXED_ZIP_DATE = (1980, 1, 1, 0, 0, 0)
RUNTIME_TOP_FILES = ("SKILL.md", "router.md")
RUNTIME_DIRS = ("core", "docs", "skills")
EXCLUDED_SEGMENTS = (".git", ".github", "tools", "tests", "evaluations", "host_infrastructure", ".venv", "__pycache__", ".pytest_cache", "dist")
EXCLUDED_DOC_SUBDIRS = ("design", "specs")
REPO_ONLY_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\n]*(?:evaluations/|design/|specs/)[^)\n]*)\)")
FORBIDDEN_PERSONAL_PATTERNS = (re.compile(r"/home/main/"), re.compile(r"C:\\\\Users\\\\"), re.compile(r"\.gemini/antigravity/brain/"))

PROFILES: dict[str, dict[str, str]] = {
    "portable": {"skill_subdir": "scriptorium", "zip_name": "scriptorium-portable.zip"},
    "codex": {"skill_subdir": ".agents/skills/scriptorium", "zip_name": "scriptorium-codex.zip"},
    "claude": {"skill_subdir": "skills/scriptorium", "zip_name": "scriptorium-claude-plugin.zip"},
    "gemini": {"skill_subdir": ".gemini/skills/scriptorium", "zip_name": "scriptorium-gemini.zip"},
    "copilot": {"skill_subdir": ".github/skills/scriptorium", "zip_name": "scriptorium-copilot.zip"},
}


def _source_commit(repo_root: Path) -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_root, text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _plugin_meta(repo_root: Path) -> dict[str, Any]:
    p = repo_root / ".claude-plugin" / "plugin.json"
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"name": "scriptorium", "version": "2.0.0", "description": "Scriptorium educational note-generation skill."}


def _collect_runtime_files(repo_root: Path) -> list[str]:
    files: list[str] = []
    for fname in RUNTIME_TOP_FILES:
        if (repo_root / fname).is_file():
            files.append(fname)
    for dname in RUNTIME_DIRS:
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


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_deterministic_zip(source_dir: Path, zip_path: Path) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in sorted(source_dir.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(source_dir).as_posix()
            zi = zipfile.ZipInfo(filename=rel, date_time=FIXED_ZIP_DATE)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o644 & 0xFFFF) << 16
            zf.writestr(zi, p.read_bytes())


def build_profile(repo_root: Path, output_dir: Path, profile: str) -> dict[str, Any]:
    if profile not in PROFILES:
        raise ValueError(f"Unknown distribution profile: {profile}")
    spec = PROFILES[profile]
    meta = _plugin_meta(repo_root)
    commit = _source_commit(repo_root)
    profile_root = output_dir / ("claude-plugin" if profile == "claude" else profile)
    if profile_root.exists():
        shutil.rmtree(profile_root)
    skill_root = profile_root / spec["skill_subdir"]
    skill_root.mkdir(parents=True, exist_ok=True)

    runtime_files = _collect_runtime_files(repo_root)
    manifest_files: list[dict[str, Any]] = []
    for rel in runtime_files:
        src = repo_root / rel
        dst = skill_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel.endswith(".md"):
            txt = src.read_text(encoding="utf-8")
            txt = REPO_ONLY_LINK_RE.sub(lambda m: f"{m.group(1)} (repository-only reference)", txt)
            data = txt.encode("utf-8")
        else:
            data = src.read_bytes()
        dst.write_bytes(data)
        manifest_files.append({"path": rel, "sha256": _sha256_bytes(data), "size": len(data)})

    if profile == "claude":
        cp_dir = profile_root / ".claude-plugin"
        cp_dir.mkdir(parents=True, exist_ok=True)
        (cp_dir / "plugin.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    manifest = {
        "package_name": meta.get("name", "scriptorium"),
        "version": meta.get("version", "2.0.0"),
        "distribution_profile": profile,
        "source_commit": commit,
        "commands": [
            "scribe-notes",
            "scribe-ytnotes",
            "scribe-doubt",
            "scribe-quiz",
            "scribe-audit",
            "scribe-setfolder",
        ],
        "files": manifest_files,
    }
    (skill_root / "scriptorium-manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )

    zip_path = profile_root / spec["zip_name"]
    _write_deterministic_zip(profile_root, zip_path)
    return {
        "profile": profile,
        "profile_root": str(profile_root),
        "skill_root": str(skill_root),
        "zip_path": str(zip_path),
        "file_count": len(manifest_files),
        "zip_bytes": zip_path.stat().st_size,
    }


def verify_package(skill_root: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = skill_root / "scriptorium-manifest.json"
    if not manifest_path.is_file():
        return [f"missing manifest: {manifest_path}"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"invalid manifest JSON: {exc}"]

    for req in ("SKILL.md", "router.md", "core/runtime_pipeline.md", "docs/dispatch/master-registry.yaml", "docs/dispatch/policy-registry.yaml"):
        if not (skill_root / req).is_file():
            errors.append(f"missing required package file: {req}")

    # Verify manifest hashes & absence of excluded paths
    listed = manifest.get("files", [])
    seen_paths: set[str] = set()
    for entry in listed:
        rel = entry.get("path", "")
        seen_paths.add(rel)
        if any(seg in Path(rel).parts for seg in EXCLUDED_SEGMENTS):
            errors.append(f"excluded maintainer/repo path packaged: {rel}")
        fp = skill_root / rel
        if not fp.is_file():
            errors.append(f"manifest file missing on disk: {rel}")
            continue
        actual_hash = _sha256_bytes(fp.read_bytes())
        if actual_hash != entry.get("sha256"):
            errors.append(f"hash mismatch for {rel}")
        if rel.endswith((".md", ".yaml", ".yml", ".json")):
            txt = fp.read_text(encoding="utf-8", errors="replace")
            for pat in FORBIDDEN_PERSONAL_PATTERNS:
                if pat.search(txt):
                    errors.append(f"personal/machine path leaked in {rel}: {pat.pattern}")

    # Run static validator checks inside the self-contained skill_root
    res = vr.run_validation(skill_root, selected_checks=["links", "anchors", "references", "json", "yaml", "dependencies"])
    for f in res["findings"]:
        if f["severity"] == "error":
            errors.append(f"({f['check']}) {f['path']}:{f['line']} - {f['message']}")
    return errors


def sync_adapters(repo_root: Path) -> list[str]:
    """Synchronize workspace discovery wrappers under .agents/.claude/.gemini from canonical SKILL.md & skills/."""
    updated: list[str] = []
    prefixes = (".agents/skills", ".claude/skills", ".gemini/skills")
    root_text = (repo_root / "SKILL.md").read_text(encoding="utf-8")
    root_fm = vr._parse_frontmatter(root_text) or {}
    root_desc = str(root_fm.get("description", "")).strip()

    root_wrapper = (
        f"---\nname: scriptorium\ndescription: {root_desc}\n---\n\n"
        "# scriptorium\n\n"
        "Read [the complete skill](../../../SKILL.md) before starting the task. "
        "Follow its instructions and resolve its references from its own location.\n"
    )
    for pref in prefixes:
        target = repo_root / pref / "scriptorium" / "SKILL.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.is_file() or target.read_text(encoding="utf-8") != root_wrapper:
            target.write_text(root_wrapper, encoding="utf-8")
            updated.append(target.relative_to(repo_root).as_posix())

    for cmd_dir in sorted((repo_root / "skills").iterdir()):
        canon = cmd_dir / "SKILL.md"
        if not cmd_dir.is_dir() or not canon.is_file():
            continue
        cmd = cmd_dir.name
        fm = vr._parse_frontmatter(canon.read_text(encoding="utf-8")) or {}
        desc = str(fm.get("description", "")).strip()
        wrapper = (
            f"---\nname: {cmd}\ndescription: {desc}\n---\n\n"
            f"# {cmd}\n\n"
            f"Read [the complete skill](../../../skills/{cmd}/SKILL.md) before starting the task. "
            "Follow its instructions and resolve its references from its own location.\n"
        )
        for pref in prefixes:
            target = repo_root / pref / cmd / "SKILL.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.is_file() or target.read_text(encoding="utf-8") != wrapper:
                target.write_text(wrapper, encoding="utf-8")
                updated.append(target.relative_to(repo_root).as_posix())
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build and verify Scriptorium skill distribution packages.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="Repository root.")
    parser.add_argument("--output-dir", type=Path, default=None, help="Output directory (defaults to <root>/dist).")
    parser.add_argument("--target", choices=[*PROFILES.keys(), "all"], default="all", help="Distribution target.")
    parser.add_argument("--check", action="store_true", help="Verify generated packages after building (or existing packages).")
    parser.add_argument("--sync-adapters", action="store_true", help="Synchronize workspace discovery adapters from canonical skills.")
    args = parser.parse_args(argv)

    repo_root = args.root.resolve()
    output_dir = (args.output_dir or (repo_root / "dist")).resolve()

    if args.sync_adapters:
        changed = sync_adapters(repo_root)
        print(f"Adapter sync complete: {len(changed)} files updated.")
        if not args.check and args.target == "all":
            return 0

    targets = list(PROFILES.keys()) if args.target == "all" else [args.target]
    built = [build_profile(repo_root, output_dir, t) for t in targets]
    for info in built:
        print(f"Built {info['profile']}: {info['file_count']} files -> {info['zip_path']} ({info['zip_bytes']} B)")

    if args.check:
        all_errors: list[str] = []
        for info in built:
            errs = verify_package(Path(info["skill_root"]))
            if errs:
                all_errors.extend(f"[{info['profile']}] {e}" for e in errs)
        if all_errors:
            for e in all_errors:
                print(f"[ERROR] {e}")
            return 1
        print(f"Verified {len(built)} package(s): 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
