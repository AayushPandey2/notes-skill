"""Deterministic negative-control and orchestration tests for tools/evaluate.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
import evaluate as ev  # noqa: E402


def test_repo_evaluation_definitions_valid() -> None:
    assert ev.validate_evaluation_definitions(REPO_ROOT) == []


def test_prepare_and_blind_review_isolate_references_and_identities(tmp_path: Path) -> None:
    run_dir = ev.prepare_run(REPO_ROOT, "smoke", "cand-x", tmp_path / "run_x", host="test-host", model_id="m-1")
    exp = json.loads((run_dir / "experiment.json").read_text(encoding="utf-8"))
    assert exp["candidate_id"] == "cand-x"
    assert exp["input_tokens"] is None
    # Evaluator-only references must never be staged inside candidate case dirs
    assert not list(run_dir.rglob("*references*"))
    assert (run_dir / "cases/M3-STRICT-001/fixtures/strict_ohms_law.md").is_file()

    a1 = tmp_path / "a1.md"
    a2 = tmp_path / "a2.md"
    a1.write_text("# A1\n", encoding="utf-8")
    a2.write_text("# A2\n", encoding="utf-8")
    blind_dir = ev.prepare_blind_review([("baseline", a1), ("candidate", a2)], tmp_path / "blind")
    assert (blind_dir / "blind_mapping.json").is_file()
    assert len(list((blind_dir / "packets").rglob("*.md"))) == 2


def test_inspect_artifact_negative_and_positive_controls(tmp_path: Path) -> None:
    bad = tmp_path / "bad.md"
    bad.write_text(
        "# No YAML\n\n```mermaid\ngraph TD; A-->B;\n```\n\n"
        "![[assets/nonexistent.png]]\n\n"
        "| A | B |\n|---|---|\n| $P(A|B)$ | 1 |\n\n"
        "https://unauthorized.example.org/data\n",
        encoding="utf-8",
    )
    res_bad = ev.inspect_artifact(bad, case={"environment": {"external_browsing_allowed": False}})
    assert res_bad["passed"] is False
    assert len(res_bad["defects"]) == 5

    good = tmp_path / "good.md"
    good.write_text(
        "---\ntopic: Ohm\n---\n\n# Ohm\n\nValid alternative notation $I = V/R$.\n"
        "Limitation: external visual acquisition unavailable; prose fallback provided.\n",
        encoding="utf-8",
    )
    res_good = ev.inspect_artifact(good, case={"environment": {"external_browsing_allowed": False}})
    assert res_good["passed"] is True


def test_evaluate_gate_overrides_and_validation() -> None:
    # Critical defect overrides high numerical score (95/100)
    rej_crit = ev.evaluate_gate(
        {
            "case_id": "M1-DAMPED-001",
            "anonymous_output_id": "Output_R01",
            "experiment_id": "cand-smoke",
            "overall_score": 95.0,
            "criteria": {"math": {"score": 5, "essential": True, "applicable": True}},
            "critical_defects": [{"id": "C-1", "evidence": "line 42: dropped factor 1/2"}],
        }
    )
    assert rej_crit["verdict"] == "REJECTED"

    # Essential floor < 4 rejects even with 0 critical defects
    rej_floor = ev.evaluate_gate(
        {
            "case_id": "M1-DAMPED-001",
            "anonymous_output_id": "Output_R02",
            "experiment_id": "cand-smoke",
            "overall_score": 88.0,
            "criteria": {"visual": {"score": 3, "essential": True, "applicable": True}},
            "critical_defects": [],
        }
    )
    assert rej_floor["verdict"] == "REJECTED"

    # Missing evidence on critical defect fails schema validation
    with pytest.raises(ValueError, match="concrete evidence"):
        ev.evaluate_gate(
            {
                "case_id": "X",
                "anonymous_output_id": "Output_R03",
                "experiment_id": "cand",
                "overall_score": 70,
                "criteria": {},
                "critical_defects": [{"id": "C-2"}],
            }
        )

    # Clean pass
    acc = ev.evaluate_gate(
        {
            "case_id": "M3-STRICT-001",
            "anonymous_output_id": "Output_R04",
            "experiment_id": "cand-smoke",
            "overall_score": 94.0,
            "criteria": {"accuracy": {"score": 5, "essential": True, "applicable": True}},
            "critical_defects": [],
        }
    )
    assert acc["verdict"] == "ACCEPTED"


def test_compare_runs_detects_incompatible_conditions(tmp_path: Path) -> None:
    d1 = ev.prepare_run(REPO_ROOT, "smoke", "base", tmp_path / "b", host="host-a", model_id="m-1")
    d2 = ev.prepare_run(REPO_ROOT, "smoke", "cand", tmp_path / "c", host="host-b", model_id="m-1")
    cmp_res = ev.compare_runs(d1, d2)
    assert cmp_res["comparable"] is False
    assert any("host:" in m for m in cmp_res["condition_mismatches"])


def test_inspect_artifact_intra_note_heading_checks(tmp_path: Path) -> None:
    good = tmp_path / "good.md"
    good.write_text(
        "---\ntopic: Test\n---\n\n"
        "- [[#1. Intro: Setup & Overview|Intro]]\n"
        "- [[Other Note#Missing Heading]]\n"
        "- `[[#Not A Real Heading]]`\n\n"
        "## 1. Intro: Setup & Overview\n\nBody.\n",
        encoding="utf-8",
    )
    res_good = ev.inspect_artifact(good)
    assert res_good["passed"] is True, res_good

    bad = tmp_path / "bad.md"
    bad.write_text(
        "---\ntopic: Test\n---\n\n"
        "- [[#5. Old Heading Name|Sec 5]]\n\n"
        "## 5. Renamed Heading\n\nBody.\n",
        encoding="utf-8",
    )
    res_bad = ev.inspect_artifact(bad)
    assert res_bad["passed"] is False
    assert any("broken intra-note heading link '[[#5. Old Heading Name]]'" in d for d in res_bad["defects"])
