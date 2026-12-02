"""Deterministic unit tests for tools/validate_repository.py using synthetic temp fixtures."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate_repository as vr  # noqa: E402


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_links_and_anchors_valid_invalid_and_placeholders(tmp_path: Path) -> None:
    _write(
        tmp_path / "a.md",
        "# Title One\n\n## Sub Section\n\n"
        "[ok](b.md#target-heading)\n"
        "[placeholder](<path/to/note.md>)\n"
        "[bad-link](missing.md)\n"
        "[bad-anchor](b.md#does-not-exist)\n"
        "```markdown\n[ignored-in-code](nope.md)\n```\n",
    )
    _write(tmp_path / "b.md", "# Target Heading\n\nBody.\n")

    res = vr.run_validation(tmp_path, selected_checks=["links", "anchors"])
    msgs = [f["message"] for f in res["findings"]]
    assert res["summary"]["errors"] == 2
    assert any("broken local link: missing.md" in m for m in msgs)
    assert any("broken target heading anchor: b.md#does-not-exist" in m for m in msgs)


def test_duplicates_and_blocks(tmp_path: Path) -> None:
    block = "This is a repeated instructional requirement line one.\n" \
            "This is a repeated instructional requirement line two.\n" \
            "This is a repeated instructional requirement line three.\n"
    _write(tmp_path / "one.md", f"# One\n\n{block}")
    _write(tmp_path / "two.md", f"# Two\n\n{block}")
    _write(tmp_path / "copy1.txt", "identical payload")
    _write(tmp_path / "copy2.txt", "identical payload")

    res = vr.run_validation(tmp_path, selected_checks=["duplicates", "blocks"], min_block_lines=3)
    assert res["summary"]["errors"] == 0
    assert res["summary"]["warnings"] == 1  # unexpected duplicate copy1/copy2
    assert any("repeated 3-line block" in f["message"] for f in res["findings"])


def test_json_malformed_and_duplicate_keys(tmp_path: Path) -> None:
    _write(tmp_path / "bad.json", "{not valid json")
    _write(tmp_path / "dup.json", '{"a": 1, "a": 2}')

    res = vr.run_validation(tmp_path, selected_checks=["json"])
    assert res["summary"]["errors"] == 2
    assert vr.main(["--root", str(tmp_path), "--check", "json"]) == 1


def test_yaml_malformed_and_missing_registry_target(tmp_path: Path) -> None:
    _write(
        tmp_path / "docs/dispatch/master-registry.yaml",
        "masters:\n  M1: {intent: learn, path: docs/missing.md}\n"
        "artifact_policy: {}\nvariants: {}\nsubtemplates: {}\npublic_commands: []\n",
    )
    _write(tmp_path / "dup.yaml", "key: 1\nkey: 2\n")

    res = vr.run_validation(tmp_path, selected_checks=["yaml"])
    assert res["summary"]["errors"] == 2


def test_adapter_description_drift(tmp_path: Path) -> None:
    _write(tmp_path / "SKILL.md", "---\nname: scriptorium\ndescription: root\n---\n")
    _write(tmp_path / "skills/scribe-notes/SKILL.md", "---\nname: scribe-notes\ndescription: canonical\n---\n")
    for prefix in (".agents/skills", ".claude/skills", ".gemini/skills"):
        _write(tmp_path / prefix / "scriptorium/SKILL.md", "---\nname: scriptorium\ndescription: root\n---\n")
        desc = "drifted" if prefix == ".gemini/skills" else "canonical"
        _write(tmp_path / prefix / "scribe-notes/SKILL.md", f"---\nname: scribe-notes\ndescription: {desc}\n---\n")

    res = vr.run_validation(tmp_path, selected_checks=["adapters"])
    assert res["summary"]["errors"] == 1
    assert any("description drift" in f["message"] for f in res["findings"])


def test_read_only_json_output_and_zero_exit(tmp_path: Path, capsys) -> None:
    f = _write(tmp_path / "clean.md", "# Clean\n\nValid text.\n")
    before = f.read_bytes()
    code = vr.main(["--root", str(tmp_path), "--check", "links", "--format", "json"])
    out = json.loads(capsys.readouterr().out)
    assert code == 0
    assert out["summary"]["errors"] == 0
    assert f.read_bytes() == before


def test_policy_registry_validation(tmp_path: Path) -> None:
    _write(tmp_path / "SKILL.md", "# Root\n")
    _write(
        tmp_path / "docs/dispatch/policy-registry.yaml",
        "resolution_order: [determine_command]\n"
        "policies:\n"
        "  gov:\n"
        "    id: GOV-001\n"
        "    path: SKILL.md\n"
        "  bad:\n"
        "    id: GOV-001\n"
        "    path: missing.md\n"
        "    prerequisites: [UNKNOWN-999]\n",
    )
    res = vr.run_validation(tmp_path, selected_checks=["yaml"])
    assert res["summary"]["errors"] == 3


def test_inline_code_placeholder_not_rejected_and_role_checked(tmp_path: Path) -> None:
    _write(
        tmp_path / "SKILL.md",
        "# Skill\n\nExample `[note](placeholder.md)` and ``[x](also_missing.md)`` and \\`[y](ok.md)`.\n",
    )
    res_links = vr.run_validation(tmp_path, selected_checks=["links"])
    assert res_links["summary"]["errors"] == 0

    _write(tmp_path / "docs/blueprints/formats/deep-notes.md", "# Deep\n")
    _write(
        tmp_path / "docs/dispatch/master-registry.yaml",
        "masters:\n"
        "  M1: {intent: comp, path: docs/blueprints/formats/deep-notes.md}\n"
        "artifact_policy:\n"
        "  M1:\n"
        "    bundle_members: [theory, bogus_role]\n"
        "variants: {}\n"
        "subtemplates: {}\n"
        "public_commands: [scribe-notes]\n",
    )
    res_yaml = vr.run_validation(tmp_path, selected_checks=["yaml"])
    assert any("invalid role: 'bogus_role'" in f["message"] for f in res_yaml["findings"])
