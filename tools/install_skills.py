#!/usr/bin/env python3
"""Safe, ownership-aware Scriptorium installer, updater, and uninstaller."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import stat
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _validate_dest_root(dest_root: Path) -> Path:
    if dest_root.is_symlink():
        raise ValueError(f"Refusing symlink destination root: {dest_root}")
    for parent in dest_root.parents:
        if parent.is_symlink():
            raise ValueError(f"Refusing destination inside symlink ancestor: {parent}")
    return dest_root.resolve()


def _safe_extract_zip(zip_path: Path, extract_dir: Path) -> Path:
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            name = member.filename
            if name.startswith("/") or "\\" in name:
                raise ValueError(f"Unsafe archive path: {name}")
            parts = Path(name).parts
            if ".." in parts:
                raise ValueError(f"Path traversal in archive member: {name}")
            mode = (member.external_attr >> 16) & 0o170000
            if stat.S_ISLNK(mode):
                raise ValueError(f"Symlink member rejected in archive: {name}")
            target = (extract_dir / name).resolve()
            try:
                target.relative_to(extract_dir.resolve())
            except ValueError as exc:
                raise ValueError(f"Archive member escapes extraction root: {name}") from exc
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(member.filename))
    manifests = list(extract_dir.rglob("scriptorium-manifest.json"))
    if len(manifests) != 1:
        raise ValueError(f"Expected 1 scriptorium-manifest.json in archive, found {len(manifests)}")
    return manifests[0].parent


def _load_manifest(skill_dir: Path) -> dict[str, Any]:
    mp = skill_dir / "scriptorium-manifest.json"
    if not mp.is_file():
        raise ValueError(f"No scriptorium-manifest.json at {skill_dir}")
    return json.loads(mp.read_text(encoding="utf-8"))


def _resolve_source_skill_dir(package_path: Path, tmp_dir: Path) -> Path:
    if package_path.is_dir():
        if (package_path / "scriptorium-manifest.json").is_file():
            return package_path
        manifests = list(package_path.rglob("scriptorium-manifest.json"))
        if len(manifests) == 1:
            return manifests[0].parent
        raise ValueError(f"Could not uniquely locate scriptorium-manifest.json under {package_path}")
    if package_path.is_file() and package_path.suffix == ".zip":
        return _safe_extract_zip(package_path, tmp_dir)
    raise ValueError(f"Unsupported package source: {package_path}")


def install_or_update(
    package_path: Path,
    dest_root: Path,
    mode: str,
    dry_run: bool = False,
    force_modified: bool = False,
) -> dict[str, Any]:
    resolved_dest = _validate_dest_root(dest_root)
    target_skill_dir = resolved_dest / "scriptorium"

    with tempfile.TemporaryDirectory() as td:
        src_skill_dir = _resolve_source_skill_dir(package_path, Path(td))
        new_manifest = _load_manifest(src_skill_dir)
        new_files = {e["path"]: e for e in new_manifest.get("files", [])}

        existing_manifest: dict[str, Any] | None = None
        if target_skill_dir.exists():
            if not (target_skill_dir / "scriptorium-manifest.json").is_file():
                raise ValueError(
                    f"Destination {target_skill_dir} exists without scriptorium-manifest.json; refusing to overwrite unrelated skill."
                )
            if mode == "install":
                raise ValueError(f"Existing Scriptorium installation found at {target_skill_dir}; use --update.")
            existing_manifest = _load_manifest(target_skill_dir)
        elif mode == "update":
            raise ValueError(f"No existing Scriptorium installation at {target_skill_dir} to update.")

        modified_locally: list[str] = []
        obsolete_files: list[str] = []
        if existing_manifest is not None:
            for e in existing_manifest.get("files", []):
                rel = e["path"]
                fp = target_skill_dir / rel
                if fp.is_file() and _sha256(fp.read_bytes()) != e.get("sha256"):
                    modified_locally.append(rel)
                if rel not in new_files and fp.is_file():
                    obsolete_files.append(rel)

        if modified_locally and not force_modified:
            raise ValueError(
                f"Locally modified installed files detected ({', '.join(modified_locally)}); pass --force-modified to overwrite."
            )

        plan = {
            "action": mode,
            "target": str(target_skill_dir),
            "write_count": len(new_files) + 1,
            "remove_obsolete": obsolete_files,
            "dry_run": dry_run,
        }
        if dry_run:
            return plan

        target_skill_dir.mkdir(parents=True, exist_ok=True)
        for rel in new_files:
            src = src_skill_dir / rel
            dst = target_skill_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(src.read_bytes())
        (target_skill_dir / "scriptorium-manifest.json").write_bytes(
            (src_skill_dir / "scriptorium-manifest.json").read_bytes()
        )
        for rel in obsolete_files:
            fp = target_skill_dir / rel
            if fp.is_file():
                fp.unlink()
        return plan


def uninstall(dest_root: Path, dry_run: bool = False) -> dict[str, Any]:
    resolved_dest = _validate_dest_root(dest_root)
    target_skill_dir = resolved_dest / "scriptorium"
    if not target_skill_dir.exists():
        raise ValueError(f"No Scriptorium directory at {target_skill_dir}")
    manifest = _load_manifest(target_skill_dir)
    owned = [e["path"] for e in manifest.get("files", [])] + ["scriptorium-manifest.json"]
    if dry_run:
        return {"action": "uninstall", "target": str(target_skill_dir), "remove_count": len(owned), "dry_run": True}

    removed = 0
    for rel in owned:
        fp = target_skill_dir / rel
        if fp.is_file():
            fp.unlink()
            removed += 1
    # Remove empty directories bottom-up inside target_skill_dir only
    for d in sorted((p for p in target_skill_dir.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
        if not any(d.iterdir()):
            d.rmdir()
    if target_skill_dir.is_dir() and not any(target_skill_dir.iterdir()):
        target_skill_dir.rmdir()
    return {"action": "uninstall", "target": str(target_skill_dir), "remove_count": removed, "dry_run": False}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Safe ownership-aware Scriptorium installer/updater/uninstaller.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--install", action="store_true")
    group.add_argument("--update", action="store_true")
    group.add_argument("--uninstall", action="store_true")
    parser.add_argument("--package", type=Path, help="Built package directory or zip archive.")
    parser.add_argument("--dest", type=Path, required=True, help="Target skills parent directory (e.g. ~/.agents/skills).")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force-modified", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.uninstall:
            res = uninstall(args.dest, dry_run=args.dry_run)
        else:
            if args.package is None:
                parser.error("--package is required with --install or --update")
            mode = "install" if args.install else "update"
            res = install_or_update(args.package, args.dest, mode=mode, dry_run=args.dry_run, force_modified=args.force_modified)
        print(json.dumps(res, indent=2))
        return 0
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
