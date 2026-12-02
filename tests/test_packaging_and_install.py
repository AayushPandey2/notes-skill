"""Deterministic tests for tools/package_skills.py and tools/install_skills.py."""

from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import install_skills as inst  # noqa: E402
import package_skills as pkg  # noqa: E402


def test_reproducible_portable_build_and_verify(tmp_path: Path) -> None:
    out1 = tmp_path / "b1"
    out2 = tmp_path / "b2"
    info1 = pkg.build_profile(REPO_ROOT, out1, "portable")
    info2 = pkg.build_profile(REPO_ROOT, out2, "portable")

    assert pkg.verify_package(Path(info1["skill_root"])) == []
    h1 = hashlib.sha256(Path(info1["zip_path"]).read_bytes()).hexdigest()
    h2 = hashlib.sha256(Path(info2["zip_path"]).read_bytes()).hexdigest()
    assert h1 == h2


def test_negative_control_defective_package_fails(tmp_path: Path) -> None:
    info = pkg.build_profile(REPO_ROOT, tmp_path / "out", "portable")
    sroot = Path(info["skill_root"])
    (sroot / "core/runtime_pipeline.md").unlink()
    errs = pkg.verify_package(sroot)
    assert any("missing required package file" in e or "hash mismatch" in e for e in errs)


def test_install_update_uninstall_and_safety(tmp_path: Path) -> None:
    built = pkg.build_profile(REPO_ROOT, tmp_path / "dist", "portable")
    zip_path = Path(built["zip_path"])

    dest = tmp_path / "user_skills"
    dest.mkdir()
    unrelated = dest / "other-skill"
    unrelated.mkdir()
    (unrelated / "SKILL.md").write_text("keep me", encoding="utf-8")

    # Dry-run writes nothing
    dry = inst.install_or_update(zip_path, dest, mode="install", dry_run=True)
    assert dry["dry_run"] is True
    assert not (dest / "scriptorium").exists()

    # Actual install from zip into isolated dest
    res = inst.install_or_update(zip_path, dest, mode="install")
    assert res["write_count"] > 100
    installed = dest / "scriptorium"
    assert (installed / "SKILL.md").is_file()
    assert pkg.verify_package(installed) == []

    # Repeat install rejected without --update
    with pytest.raises(ValueError, match="Existing Scriptorium installation"):
        inst.install_or_update(zip_path, dest, mode="install")

    # Local modification blocks update unless forced
    (installed / "router.md").write_text("user edit", encoding="utf-8")
    with pytest.raises(ValueError, match="Locally modified"):
        inst.install_or_update(zip_path, dest, mode="update")

    # Obsolete file in previous manifest is removed on forced update
    manifest_p = installed / "scriptorium-manifest.json"
    m = json.loads(manifest_p.read_text(encoding="utf-8"))
    (installed / "obsolete.md").write_text("old", encoding="utf-8")
    m["files"].append({"path": "obsolete.md", "sha256": hashlib.sha256(b"old").hexdigest(), "size": 3})
    manifest_p.write_text(json.dumps(m), encoding="utf-8")

    upd = inst.install_or_update(zip_path, dest, mode="update", force_modified=True)
    assert "obsolete.md" in upd["remove_obsolete"]
    assert not (installed / "obsolete.md").exists()

    # Uninstall removes only scriptorium-owned files, leaving unrelated skill intact
    inst.uninstall(dest)
    assert not installed.exists()
    assert (unrelated / "SKILL.md").read_text(encoding="utf-8") == "keep me"


def test_refuses_overwrite_unrelated_scriptorium_and_unsafe_zip(tmp_path: Path) -> None:
    dest = tmp_path / "dest"
    (dest / "scriptorium").mkdir(parents=True)
    (dest / "scriptorium" / "custom.txt").write_text("unrelated", encoding="utf-8")
    built = pkg.build_profile(REPO_ROOT, tmp_path / "dist", "portable")
    with pytest.raises(ValueError, match="refusing to overwrite"):
        inst.install_or_update(Path(built["zip_path"]), dest, mode="install")

    bad_zip = tmp_path / "evil.zip"
    with zipfile.ZipFile(bad_zip, "w") as zf:
        zf.writestr("../escape.txt", "evil")
    with pytest.raises(ValueError, match="Path traversal"):
        inst._safe_extract_zip(bad_zip, tmp_path / "extract")


def test_installer_blocks_symlink_overwrite_and_intermediate_escapes(tmp_path: Path) -> None:
    built = pkg.build_profile(REPO_ROOT, tmp_path / "dist", "portable")
    zip_path = Path(built["zip_path"])

    dest = tmp_path / "dest"
    dest.mkdir()
    inst.install_or_update(zip_path, dest, mode="install")
    installed = dest / "scriptorium"

    sentinel = tmp_path / "external_sentinel.txt"
    sentinel.write_text("KEEP_SENTINEL", encoding="utf-8")

    # 1. File replaced with symlink to external sentinel
    (installed / "router.md").unlink()
    (installed / "router.md").symlink_to(sentinel)
    with pytest.raises(ValueError, match="Refusing symlink"):
        inst.install_or_update(zip_path, dest, mode="update", force_modified=True)
    assert sentinel.read_text(encoding="utf-8") == "KEEP_SENTINEL"

    # 2. Dangling symlink at owned file path
    (installed / "router.md").unlink()
    (installed / "router.md").symlink_to(tmp_path / "nonexistent_target.txt")
    with pytest.raises(ValueError, match="Refusing symlink"):
        inst.install_or_update(zip_path, dest, mode="update", force_modified=True)
    assert not (tmp_path / "nonexistent_target.txt").exists()

    # 3. Restore router.md, replace intermediate directory (core/) with symlink to outside dir
    (installed / "router.md").unlink()
    inst.install_or_update(zip_path, dest, mode="update", force_modified=True)
    outside_dir = tmp_path / "outside_dir"
    outside_dir.mkdir()
    import shutil
    shutil.rmtree(installed / "core")
    (installed / "core").symlink_to(outside_dir)
    with pytest.raises(ValueError, match="Refusing symlink"):
        inst.install_or_update(zip_path, dest, mode="update", force_modified=True)
    assert list(outside_dir.iterdir()) == []

    # 4. Uninstall also refuses symlinked owned path without touching outside dir
    with pytest.raises(ValueError, match="Refusing symlink"):
        inst.uninstall(dest)
    assert outside_dir.exists()
