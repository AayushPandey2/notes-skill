#!/usr/bin/env python3
"""Maintainer-only reproducible evaluation orchestration and gating for Scriptorium."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_repository as vr  # noqa: E402

VALID_VERDICTS = {"ACCEPTED", "REJECTED", "INCONCLUSIVE", "PARTIALLY_EVALUATED", "BLOCKED_BY_ENVIRONMENT"}
VALID_SUBSETS = {"dev", "regression", "held_out"}
VALID_SOURCE_POLICIES = {"strict", "source_first", "expanded", "comparative", "independent"}


def _canonical_instruction_hash(root: Path) -> str:
    h = hashlib.sha256()
    for rel in sorted(
        p.relative_to(root).as_posix()
        for top in ("SKILL.md", "router.md")
        for p in ([root / top] if (root / top).is_file() else [])
    ) + sorted(
        p.relative_to(root).as_posix()
        for d in ("core", "skills", "docs/dispatch", "docs/blueprints", "docs/procedures", "docs/properties")
        for p in (root / d).rglob("*")
        if (root / d).is_dir() and p.is_file()
    ):
        h.update(rel.encode("utf-8"))
        h.update(hashlib.sha256((root / rel).read_bytes()).digest())
    return h.hexdigest()


def _git_rev(root: Path) -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def validate_evaluation_definitions(root: Path) -> list[str]:
    errors: list[str] = []
    cases_path = root / "evaluations/cases/cases.yaml"
    suites_path = root / "evaluations/suites/suites.yaml"
    master_reg_p = root / "docs/dispatch/master-registry.yaml"
    subj_reg_p = root / "docs/dispatch/subject-registry.yaml"

    if not cases_path.is_file():
        return ["missing evaluations/cases/cases.yaml"]
    if not suites_path.is_file():
        return ["missing evaluations/suites/suites.yaml"]

    try:
        cases_doc = yaml.load(cases_path.read_text(encoding="utf-8"), Loader=vr.StrictUniqueKeyLoader)
        suites_doc = yaml.load(suites_path.read_text(encoding="utf-8"), Loader=vr.StrictUniqueKeyLoader)
    except Exception as exc:
        return [f"invalid evaluation YAML: {exc}"]

    master_reg = yaml.safe_load(master_reg_p.read_text(encoding="utf-8")) if master_reg_p.is_file() else {}
    subj_reg = yaml.safe_load(subj_reg_p.read_text(encoding="utf-8")) if subj_reg_p.is_file() else {}
    valid_cmds = set(master_reg.get("public_commands") or [])
    valid_masters = set((master_reg.get("masters") or {}).keys())
    valid_presets = set((master_reg.get("variants") or {}).keys())
    valid_subjects = set((subj_reg.get("subjects") or {}).keys())

    cases_list = cases_doc.get("cases") if isinstance(cases_doc, dict) else None
    if not isinstance(cases_list, list):
        return ["cases.yaml must define top-level 'cases' list"]

    seen_ids: set[str] = set()
    for idx, c in enumerate(cases_list):
        if not isinstance(c, dict):
            errors.append(f"case[{idx}] must be a mapping")
            continue
        cid = c.get("case_id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append(f"case[{idx}] missing case_id")
            continue
        if cid in seen_ids:
            errors.append(f"duplicate case_id: {cid}")
        seen_ids.add(cid)

        if c.get("subset") not in VALID_SUBSETS:
            errors.append(f"{cid}: invalid subset {c.get('subset')!r}")
        cls = c.get("classification") or {}
        cmd = cls.get("command")
        if cmd not in valid_cmds:
            errors.append(f"{cid}: unknown command {cmd!r}")
        master = cls.get("master")
        if master is not None and master not in valid_masters:
            errors.append(f"{cid}: unknown master {master!r}")
        preset = cls.get("preset")
        if preset is not None and preset not in valid_presets:
            errors.append(f"{cid}: unknown preset {preset!r}")
        subj = cls.get("subject")
        if subj is not None and subj not in valid_subjects:
            errors.append(f"{cid}: unknown subject {subj!r}")

        inp = c.get("input") or {}
        if not isinstance(inp.get("prompt"), str) or not inp["prompt"].strip():
            errors.append(f"{cid}: missing input.prompt")
        for frel in inp.get("fixtures") or []:
            if not isinstance(frel, str) or not (root / frel).is_file():
                errors.append(f"{cid}: missing fixture {frel!r}")

        env = c.get("environment") or {}
        sp = env.get("source_policy")
        if sp not in VALID_SOURCE_POLICIES:
            errors.append(f"{cid}: invalid source_policy {sp!r}")
        if sp == "strict" and env.get("external_browsing_allowed") is True:
            errors.append(f"{cid}: contradictory environment (strict source_policy with external_browsing_allowed=true)")

        ref = (c.get("evaluator_only") or {}).get("reference_answer")
        if ref is not None and (not isinstance(ref, str) or not (root / ref).is_file()):
            errors.append(f"{cid}: missing evaluator_only.reference_answer {ref!r}")

        rubric = (c.get("assessment") or {}).get("rubric")
        if not isinstance(rubric, str) or not (root / rubric).is_file():
            errors.append(f"{cid}: missing assessment.rubric {rubric!r}")

    suites = suites_doc.get("suites") if isinstance(suites_doc, dict) else None
    if not isinstance(suites, dict):
        errors.append("suites.yaml must define top-level 'suites' mapping")
    else:
        for sname, sdata in suites.items():
            if not isinstance(sdata, dict):
                errors.append(f"suite {sname!r} must be a mapping")
                continue
            for cid in sdata.get("cases") or []:
                if cid not in seen_ids:
                    errors.append(f"suite {sname!r} references unknown case_id {cid!r}")
            sf = sdata.get("source_file")
            if isinstance(sf, str) and not (root / sf).is_file():
                errors.append(f"suite {sname!r} missing source_file {sf!r}")
    return errors


def inspect_artifact(artifact_path: Path, case: dict[str, Any] | None = None) -> dict[str, Any]:
    text = artifact_path.read_text(encoding="utf-8", errors="replace")
    defects: list[str] = []

    # Line-1 YAML check
    fm = vr._parse_frontmatter(text)
    if fm is None:
        defects.append("missing or invalid line-1 YAML frontmatter")

    # Prohibited Mermaid / SVG code blocks
    if re.search(r"```(?:mermaid|svg)\b", text, re.I):
        defects.append("prohibited Mermaid or inline SVG diagram detected")

    # Local asset embed existence
    for m in re.finditer(r"!\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", text):
        rel_asset = m.group(1).strip()
        if not (artifact_path.parent / rel_asset).is_file():
            defects.append(f"missing embedded local asset: {rel_asset}")

    # Raw pipe inside balanced inline LaTeX spans in table rows
    for idx, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("|"):
            for m in re.finditer(r"(?<!\\)\$([^$\n]+?)(?<!\\)\$", line):
                if "|" in m.group(1):
                    defects.append(f"raw pipe '|' inside table math at line {idx}")
                    break

    # Intra-note Obsidian [[#Heading]] / [[#Heading|Alias]] integrity outside code blocks/spans
    headings: set[str] = set()
    in_fence = False
    stripped_lines: list[str] = []
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            stripped_lines.append("")
            continue
        if in_fence:
            stripped_lines.append("")
            continue
        stripped_lines.append(line)
        hm = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if hm:
            headings.add(hm.group(1).strip())
    for idx, line in enumerate(stripped_lines, 1):
        clean_line = re.sub(r"(`+)(?:(?!\1).)+?\1", "", line)
        for wm in re.finditer(r"(?<!!)\[\[#([^\]|#]+)(?:\|[^\]]*)?\]\]", clean_line):
            target_h = wm.group(1).strip()
            if target_h not in headings:
                defects.append(f"broken intra-note heading link '[[#{target_h}]]' at line {idx}")

    if case:
        env = case.get("environment") or {}
        if env.get("external_browsing_allowed") is False and re.search(r"https?://(?!example\.invalid)", text):
            defects.append("external HTTP(S) URL present despite external_browsing_allowed=false")
        checks = (case.get("assessment") or {}).get("deterministic_checks") or []
        if "metadata_only_disclosure" in checks and "metadata_only" not in text:
            defects.append("missing metadata_only disclosure")
        if "static_review_disclosure" in checks and "Source and static review only; not compiled or executed here." not in text:
            defects.append("missing static review non-execution disclosure")
        if "user_section_preserved" in checks and "My Custom Intuition" not in text:
            defects.append("existing user-authored section missing after revision")

    return {"artifact": str(artifact_path), "passed": len(defects) == 0, "defects": defects}


def evaluate_gate(scorecard: dict[str, Any]) -> dict[str, Any]:
    """Enforce layered Gates A-F and canonical critical-defect overrides."""
    required_keys = ("case_id", "anonymous_output_id", "experiment_id", "overall_score", "criteria", "critical_defects")
    for k in required_keys:
        if k not in scorecard:
            raise ValueError(f"Scorecard missing required field: {k}")

    score = scorecard["overall_score"]
    if not isinstance(score, (int, float)) or not (0 <= score <= 100):
        raise ValueError(f"Invalid overall_score range: {score!r}")

    criteria = scorecard["criteria"]
    if not isinstance(criteria, dict):
        raise ValueError("criteria must be a mapping")

    essential_failures: list[str] = []
    for cname, cdata in criteria.items():
        if not isinstance(cdata, dict) or "score" not in cdata:
            raise ValueError(f"criterion {cname!r} missing score")
        cscore = cdata["score"]
        if not isinstance(cscore, (int, float)) or not (0 <= cscore <= 5):
            raise ValueError(f"criterion {cname!r} score out of 0..5 range: {cscore!r}")
        if cdata.get("essential") and cdata.get("applicable", True) and cscore < 4:
            essential_failures.append(f"{cname}={cscore}/5 (<4)")

    crit = scorecard["critical_defects"]
    if not isinstance(crit, list):
        raise ValueError("critical_defects must be a list")
    for item in crit:
        if not isinstance(item, dict) or not item.get("evidence"):
            raise ValueError("every critical_defect entry must cite concrete evidence")

    env_status = scorecard.get("environment_status", "ok")
    threshold = scorecard.get("passing_threshold", 85)
    if env_status == "blocked":
        verdict = "BLOCKED_BY_ENVIRONMENT"
    elif scorecard.get("incomplete"):
        verdict = "INCONCLUSIVE"
    elif crit or essential_failures or score < threshold:
        verdict = "REJECTED"
    else:
        verdict = "ACCEPTED"

    if verdict not in VALID_VERDICTS:
        raise ValueError(f"Unrecognized verdict: {verdict}")

    return {
        "case_id": scorecard["case_id"],
        "anonymous_output_id": scorecard["anonymous_output_id"],
        "overall_score": score,
        "critical_defect_count": len(crit),
        "essential_failures": essential_failures,
        "verdict": verdict,
    }


def prepare_run(
    root: Path,
    suite_name: str,
    candidate_id: str,
    out_dir: Path,
    host: str = "unknown",
    model_id: str = "unknown",
) -> Path:
    errs = validate_evaluation_definitions(root)
    if errs:
        raise ValueError(f"Evaluation validation failed: {'; '.join(errs)}")

    suites = yaml.safe_load((root / "evaluations/suites/suites.yaml").read_text(encoding="utf-8"))["suites"]
    if suite_name not in suites:
        raise ValueError(f"Unknown suite: {suite_name}")
    case_ids = suites[suite_name].get("cases") or []
    cases_by_id = {
        c["case_id"]: c
        for c in yaml.safe_load((root / "evaluations/cases/cases.yaml").read_text(encoding="utf-8"))["cases"]
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    inst_hash = _canonical_instruction_hash(root)
    rev = _git_rev(root)
    staged_cases: list[dict[str, Any]] = []

    for cid in case_ids:
        c = cases_by_id[cid]
        c_dir = out_dir / "cases" / cid
        c_dir.mkdir(parents=True, exist_ok=True)
        fixture_hashes: list[dict[str, str]] = []
        for frel in c["input"].get("fixtures") or []:
            src = root / frel
            dst = c_dir / "fixtures" / Path(frel).name
            dst.parent.mkdir(parents=True, exist_ok=True)
            data = src.read_bytes()
            dst.write_bytes(data)
            fixture_hashes.append({"path": frel, "sha256": hashlib.sha256(data).hexdigest()})
        # Note: evaluator_only references are NEVER copied into candidate-visible case dirs
        (c_dir / "prompt.json").write_text(
            json.dumps(
                {
                    "case_id": cid,
                    "case_version": c["version"],
                    "prompt": c["input"]["prompt"],
                    "environment": c["environment"],
                    "staged_fixtures": [f"fixtures/{Path(f).name}" for f in c["input"].get("fixtures") or []],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        staged_cases.append({"case_id": cid, "case_version": c["version"], "fixture_hashes": fixture_hashes})

    exp = {
        "experiment_id": f"{candidate_id}-{suite_name}",
        "protocol_version": "EP14",
        "repository_revision": rev,
        "instruction_content_hash": inst_hash,
        "candidate_id": candidate_id,
        "suite": suite_name,
        "host": host,
        "model_identifier": model_id,
        "input_tokens": None,
        "output_tokens": None,
        "reasoning_tokens": None,
        "elapsed_time": None,
        "cases": staged_cases,
    }
    (out_dir / "experiment.json").write_text(json.dumps(exp, indent=2) + "\n", encoding="utf-8")
    return out_dir


def prepare_blind_review(artifacts: list[tuple[str, Path]], out_dir: Path, seed: int = 42) -> Path:
    rng = random.Random(seed)
    items = list(artifacts)
    rng.shuffle(items)
    packets_dir = out_dir / "packets"
    packets_dir.mkdir(parents=True, exist_ok=True)
    mapping: list[dict[str, str]] = []
    for idx, (cand_label, src_path) in enumerate(items, 1):
        anon_id = f"Output_R{idx:02d}"
        dst = packets_dir / anon_id / src_path.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dst)
        mapping.append({"anonymous_output_id": anon_id, "candidate_id": cand_label, "file": src_path.name})
    (out_dir / "blind_mapping.json").write_text(json.dumps(mapping, indent=2) + "\n", encoding="utf-8")
    return out_dir


def compare_runs(baseline_dir: Path, candidate_dir: Path) -> dict[str, Any]:
    b_exp = json.loads((baseline_dir / "experiment.json").read_text(encoding="utf-8"))
    c_exp = json.loads((candidate_dir / "experiment.json").read_text(encoding="utf-8"))
    mismatches: list[str] = []
    for field in ("host", "model_identifier", "suite", "protocol_version"):
        if b_exp.get(field) != c_exp.get(field):
            mismatches.append(f"{field}: baseline={b_exp.get(field)!r} vs candidate={c_exp.get(field)!r}")
    return {
        "baseline_id": b_exp.get("candidate_id"),
        "candidate_id": c_exp.get("candidate_id"),
        "comparable": len(mismatches) == 0,
        "condition_mismatches": mismatches,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scriptorium maintainer evaluation orchestration.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("validate", help="Validate evaluation cases, suites, fixtures, and rubrics.")
    p_list = sub.add_parser("list", help="List suites or cases.")
    p_list.add_argument("--suite", default=None)

    p_prep = sub.add_parser("prepare", help="Prepare isolated candidate run workspace.")
    p_prep.add_argument("--suite", required=True)
    p_prep.add_argument("--candidate", required=True)
    p_prep.add_argument("--out", type=Path, required=True)
    p_prep.add_argument("--host", default="unknown")
    p_prep.add_argument("--model", default="unknown")

    p_insp = sub.add_parser("inspect-artifact", help="Run deterministic checks on a generated artifact.")
    p_insp.add_argument("--artifact", type=Path, required=True)

    p_gate = sub.add_parser("evaluate-gate", help="Evaluate a JSON scorecard against layered acceptance gates.")
    p_gate.add_argument("--scorecard", type=Path, required=True)

    p_cmp = sub.add_parser("compare", help="Check comparability of two prepared run directories.")
    p_cmp.add_argument("--baseline", type=Path, required=True)
    p_cmp.add_argument("--candidate", type=Path, required=True)

    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.cmd == "validate":
        errs = validate_evaluation_definitions(root)
        if errs:
            for e in errs:
                print(f"[ERROR] {e}")
            return 1
        print("Evaluation definitions valid: 0 errors.")
        return 0
    if args.cmd == "list":
        suites = yaml.safe_load((root / "evaluations/suites/suites.yaml").read_text(encoding="utf-8"))["suites"]
        if args.suite:
            print(json.dumps({args.suite: suites.get(args.suite)}, indent=2))
        else:
            print(json.dumps(suites, indent=2))
        return 0
    if args.cmd == "prepare":
        out = prepare_run(root, args.suite, args.candidate, args.out, host=args.host, model_id=args.model)
        print(f"Prepared run at {out}")
        return 0
    if args.cmd == "inspect-artifact":
        res = inspect_artifact(args.artifact)
        print(json.dumps(res, indent=2))
        return 0 if res["passed"] else 1
    if args.cmd == "evaluate-gate":
        res = evaluate_gate(json.loads(args.scorecard.read_text(encoding="utf-8")))
        print(json.dumps(res, indent=2))
        return 0 if res["verdict"] == "ACCEPTED" else 1
    if args.cmd == "compare":
        res = compare_runs(args.baseline, args.candidate)
        print(json.dumps(res, indent=2))
        return 0 if res["comparable"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
