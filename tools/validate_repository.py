#!/usr/bin/env python3
"""Read-only deterministic repository integrity validator for Scriptorium (maintainer-only)."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any
from urllib.parse import unquote

import yaml

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "node_modules"}
ADAPTER_PREFIXES = (".agents/skills/", ".claude/skills/", ".gemini/skills/")


@dataclass
class Finding:
    check: str
    severity: str  # "error" | "warning" | "info"
    path: str
    line: int | None
    message: str


class StrictUniqueKeyLoader(yaml.SafeLoader):
    """YAML SafeLoader that rejects duplicate mapping keys."""


def _construct_unique_mapping(loader: yaml.SafeLoader, node: yaml.MappingNode, deep: bool = False) -> dict[Any, Any]:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


StrictUniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


def _discover_files(root: Path) -> list[str]:
    """Return sorted repository-relative paths (using git ls-files when available)."""
    if (root / ".git").exists():
        try:
            out = subprocess.check_output(
                ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                cwd=root,
                text=True,
                stderr=subprocess.DEVNULL,
            )
            files = [p for p in out.splitlines() if p and (root / p).is_file()]
            if files:
                return sorted(files)
        except (OSError, subprocess.SubprocessError):
            pass
    files: list[str] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if any(part in SKIP_DIRS for part in Path(rel).parts):
            continue
        files.append(rel)
    return sorted(files)


def _strip_fenced_code_preserving_lines(text: str) -> list[str]:
    """Return lines with fenced code block interiors blanked to preserve 1-based line numbers."""
    out: list[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        stripped = line.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", stripped)
        if m:
            ch = m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            out.append("")
            continue
        out.append("" if in_fence else line)
    return out


def _slugify_heading(raw: str) -> tuple[str, str | None]:
    explicit_id: str | None = None
    m_id = re.search(r"\s*\{#([A-Za-z0-9_-]+)\}\s*$", raw)
    if m_id:
        explicit_id = m_id.group(1).lower()
        raw = raw[: m_id.start()]
    clean = re.sub(r"`([^`]+)`", r"\1", raw)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = clean.strip().lower()
    clean = re.sub(r"[^\w\s-]", "", clean)
    clean = re.sub(r"\s+", "-", clean)
    return clean, explicit_id


def _heading_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = defaultdict(int)
    for line in _strip_fenced_code_preserving_lines(text):
        m = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*$", line)
        if not m:
            continue
        slug, explicit_id = _slugify_heading(m.group(1))
        if explicit_id:
            anchors.add(explicit_id)
        if slug:
            n = counts[slug]
            anchors.add(f"{slug}-{n}" if n > 0 else slug)
            counts[slug] += 1
    return anchors


def _parse_frontmatter(text: str) -> dict[str, Any] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    try:
        data = yaml.load(text[4:end], Loader=StrictUniqueKeyLoader)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def check_duplicates(root: Path, files: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    hashes: dict[str, list[str]] = defaultdict(list)
    line_locs: dict[str, list[tuple[str, int]]] = defaultdict(list)

    for rel in files:
        data = (root / rel).read_bytes()
        hashes[hashlib.sha256(data).hexdigest()].append(rel)
        if rel.endswith(".md") and not rel.startswith(ADAPTER_PREFIXES):
            for idx, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
                s = line.strip()
                if len(s) >= 40 and not s.startswith(("#", "---", "|---", "```")):
                    line_locs[s].append((rel, idx))

    for digest, paths in sorted(hashes.items(), key=lambda x: x[1][0]):
        if len(paths) < 2:
            continue
        expected_adapters = all(p.startswith(ADAPTER_PREFIXES) for p in paths) and len(
            {Path(p).parts[-2:] for p in paths}
        ) == 1
        in_skill_scope = any(p.startswith(("skills/", *ADAPTER_PREFIXES)) for p in paths)
        sev = "info" if expected_adapters else ("error" if in_skill_scope else "warning")
        tag = "expected platform adapter group" if expected_adapters else "unexpected duplicate files"
        findings.append(
            Finding(
                check="duplicates",
                severity=sev,
                path=paths[0],
                line=None,
                message=f"{tag} ({len(paths)} copies, sha256:{digest[:12]}): {', '.join(paths)}",
            )
        )

    meaningful_dups = {k: v for k, v in line_locs.items() if len(v) > 1}
    findings.append(
        Finding(
            check="duplicates",
            severity="info",
            path=".",
            line=None,
            message=f"meaningful duplicate line groups (excl. adapters): {len(meaningful_dups)}",
        )
    )
    return findings


def check_blocks(root: Path, files: list[str], min_block_lines: int = 3) -> list[Finding]:
    block_locs: dict[tuple[str, ...], list[tuple[str, int]]] = defaultdict(list)
    for rel in files:
        if not rel.endswith(".md") or rel.startswith(ADAPTER_PREFIXES):
            continue
        raw = (root / rel).read_text(encoding="utf-8", errors="replace")
        lines = _strip_fenced_code_preserving_lines(raw)
        # Skip YAML frontmatter if present
        start_idx = 0
        if raw.startswith("---\n"):
            end_fm = raw.find("\n---\n", 4)
            if end_fm != -1:
                start_idx = len(raw[: end_fm + 5].splitlines())
        norm = [l.strip() for l in lines]
        for i in range(start_idx, max(start_idx, len(norm) - min_block_lines + 1)):
            blk = tuple(norm[i : i + min_block_lines])
            if all(len(x) >= 20 and not x.startswith(("---", "|---")) for x in blk):
                block_locs[blk].append((rel, i + 1))

    dup_blocks = {k: v for k, v in block_locs.items() if len(v) > 1}
    findings: list[Finding] = [
        Finding(
            check="blocks",
            severity="info",
            path=".",
            line=None,
            message=f"duplicate {min_block_lines}-line block groups (excl. adapters/code/frontmatter): {len(dup_blocks)}",
        )
    ]
    for blk, locs in list(sorted(dup_blocks.items(), key=lambda x: x[1][0]))[:25]:
        loc_str = ", ".join(f"{p}:{ln}" for p, ln in locs[:5])
        findings.append(
            Finding(
                check="blocks",
                severity="info",
                path=locs[0][0],
                line=locs[0][1],
                message=f"repeated {min_block_lines}-line block ({len(locs)}x at {loc_str}): {blk[0][:60]}",
            )
        )
    return findings


def _strip_inline_code(line: str) -> str:
    return re.sub(r"(`+)(?:(?!\1).)+?\1", "", line)


def _iter_markdown_links(text: str) -> list[tuple[int, str]]:
    """Yield (1-based line, target) for inline and reference Markdown links outside fenced/inline code."""
    lines = _strip_fenced_code_preserving_lines(text)
    ref_defs: dict[str, tuple[int, str]] = {}
    results: list[tuple[int, str]] = []
    for idx, line in enumerate(lines, 1):
        clean_line = _strip_inline_code(line)
        m_ref = re.match(r"^\s*(?<!\\)\[([^\]]+)\]:\s*(\S+)", clean_line)
        if m_ref:
            ref_defs[m_ref.group(1).lower()] = (idx, m_ref.group(2))
            results.append((idx, m_ref.group(2)))
            continue
        for m in re.finditer(r"(?<!\\)!?(?<!\\)\[[^\]]*\]\(([^)\n]+?)(?:\s+\"[^\"]*\")?\)", clean_line):
            results.append((idx, m.group(1)))
    return results


def check_links_and_anchors(root: Path, files: list[str], mode: str = "both") -> list[Finding]:
    findings: list[Finding] = []
    anchors_cache: dict[str, set[str]] = {}

    def get_anchors(rel_path: str) -> set[str]:
        if rel_path not in anchors_cache:
            p = root / rel_path
            if p.is_file():
                anchors_cache[rel_path] = _heading_anchors(p.read_text(encoding="utf-8", errors="replace"))
            else:
                anchors_cache[rel_path] = set()
        return anchors_cache[rel_path]

    for rel in files:
        if not rel.endswith(".md"):
            continue
        text = (root / rel).read_text(encoding="utf-8", errors="replace")
        rel_dir = Path(rel).parent
        for line_no, raw_tgt in _iter_markdown_links(text):
            if raw_tgt.startswith(("http://", "https://", "mailto:")):
                continue
            if raw_tgt.startswith("<") and raw_tgt.endswith(">"):
                inner = raw_tgt[1:-1]
                if " " in inner and (rel_dir / unquote(inner.split("#", 1)[0])).exists():
                    raw_tgt = inner
                else:
                    continue
            if "<" in raw_tgt or ">" in raw_tgt or raw_tgt == "":
                continue
            if raw_tgt.startswith("#"):
                if mode in ("anchors", "both"):
                    anch = unquote(raw_tgt[1:]).lower()
                    if anch not in get_anchors(rel):
                        findings.append(
                            Finding("anchors", "error", rel, line_no, f"broken local heading anchor: {raw_tgt}")
                        )
                continue
            path_part, anch = (raw_tgt.split("#", 1) + [None])[:2]
            decoded = unquote(path_part)
            resolved = (root / rel_dir / decoded).resolve() if not decoded.startswith("/") else (root / decoded.lstrip("/")).resolve()
            try:
                rel_resolved = resolved.relative_to(root.resolve()).as_posix()
            except ValueError:
                if mode in ("links", "both"):
                    findings.append(Finding("links", "error", rel, line_no, f"link escapes repository root: {raw_tgt}"))
                continue
            if not resolved.exists():
                if mode in ("links", "both"):
                    findings.append(Finding("links", "error", rel, line_no, f"broken local link: {raw_tgt}"))
            elif anch is not None and resolved.is_file() and rel_resolved.endswith(".md"):
                if mode in ("anchors", "both"):
                    if unquote(anch).lower() not in get_anchors(rel_resolved):
                        findings.append(
                            Finding("anchors", "error", rel, line_no, f"broken target heading anchor: {raw_tgt}")
                        )
    return findings


def check_bare_references(root: Path, files: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    tracked_prefixes = ("core/", "docs/", "skills/", "evaluations/", "host_infrastructure/", "tools/", "tests/")
    for rel in files:
        if not rel.endswith(".md"):
            continue
        lines = _strip_fenced_code_preserving_lines((root / rel).read_text(encoding="utf-8", errors="replace"))
        for idx, line in enumerate(lines, 1):
            for m in re.finditer(r"`([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+\.(?:md|yaml|yml|py|toml|json))`", line):
                cand = m.group(1)
                if "<" in cand or "*" in cand or not cand.startswith(tracked_prefixes):
                    continue
                if not (root / cand).exists():
                    findings.append(
                        Finding("references", "error", rel, idx, f"unresolved bare repository reference: `{cand}`")
                    )
    return findings


def check_json_integrity(root: Path, files: list[str]) -> list[Finding]:
    findings: list[Finding] = []

    def no_dup_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        obj: dict[str, Any] = {}
        for k, v in pairs:
            if k in obj:
                raise ValueError(f"duplicate JSON key: {k!r}")
            obj[k] = v
        return obj

    for rel in files:
        if not rel.endswith(".json"):
            continue
        raw = (root / rel).read_text(encoding="utf-8", errors="replace")
        try:
            data = json.loads(raw, object_pairs_hook=no_dup_pairs)
        except Exception as exc:
            findings.append(Finding("json", "error", rel, None, f"invalid JSON: {exc}"))
            continue

        if rel == "evaluations/evals.json":
            if not isinstance(data, dict) or not isinstance(data.get("evals"), list):
                findings.append(Finding("json", "error", rel, None, "evals.json must contain top-level 'evals' list"))
                continue
            seen_ids: set[Any] = set()
            seen_prompts: dict[str, Any] = {}
            for item in data["evals"]:
                if not isinstance(item, dict):
                    findings.append(Finding("json", "error", rel, None, "eval entry must be an object"))
                    continue
                eid = item.get("id")
                prompt = item.get("prompt")
                if eid in seen_ids:
                    findings.append(Finding("json", "error", rel, None, f"duplicate eval id: {eid!r}"))
                seen_ids.add(eid)
                if not isinstance(prompt, str) or not prompt.strip():
                    findings.append(Finding("json", "error", rel, None, f"eval id={eid!r} missing non-empty prompt"))
                else:
                    if prompt in seen_prompts:
                        findings.append(
                            Finding(
                                "json",
                                "warning",
                                rel,
                                None,
                                f"duplicate prompt text on eval id={eid!r} (first seen on id={seen_prompts[prompt]!r})",
                            )
                        )
                    seen_prompts[prompt] = eid
                for fref in item.get("files", []) or []:
                    if isinstance(fref, str) and not (root / fref).exists():
                        findings.append(
                            Finding("json", "error", rel, None, f"eval id={eid!r} references missing file: {fref}")
                        )

        if rel == "docs/procedures/sourcing/research-policy-registry.json" and isinstance(data, dict):
            dims = data.get("permission_dimensions") or []
            modes = data.get("modes") or {}
            if not isinstance(dims, list) or not isinstance(modes, dict) or not modes:
                findings.append(Finding("json", "error", rel, None, "missing permission_dimensions or modes"))
            else:
                for mode_id, entry in modes.items():
                    perms = entry.get("permissions") if isinstance(entry, dict) else None
                    if not isinstance(perms, dict) or any(d not in perms for d in dims):
                        findings.append(
                            Finding("json", "error", rel, None, f"mode {mode_id!r} missing granular permission keys")
                        )
    return findings


def check_yaml_integrity(root: Path, files: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for rel in files:
        if not rel.endswith((".yaml", ".yml")):
            continue
        raw = (root / rel).read_text(encoding="utf-8", errors="replace")
        try:
            data = yaml.load(raw, Loader=StrictUniqueKeyLoader)
        except Exception as exc:
            findings.append(Finding("yaml", "error", rel, None, f"invalid YAML: {exc}"))
            continue

        if rel == "docs/dispatch/master-registry.yaml" and isinstance(data, dict):
            for req in ("masters", "artifact_policy", "variants", "subtemplates", "public_commands"):
                if req not in data:
                    findings.append(Finding("yaml", "error", rel, None, f"missing required section: {req}"))
            masters_map = data.get("masters") or {}
            for section in ("masters", "variants"):
                for k, v in (data.get(section) or {}).items():
                    if isinstance(v, dict):
                        if section == "variants" and isinstance(v.get("master"), str) and v["master"] not in masters_map:
                            findings.append(Finding("yaml", "error", rel, None, f"variants.{k}.master unknown: {v['master']}"))
                        for pkey in ("path", "format_blueprint"):
                            if isinstance(v.get(pkey), str):
                                tgt = (root / v[pkey]).resolve()
                                try:
                                    tgt.relative_to(root.resolve())
                                except ValueError:
                                    findings.append(Finding("yaml", "error", rel, None, f"{section}.{k}.{pkey} escapes repo: {v[pkey]}"))
                                    continue
                                if not tgt.exists():
                                    findings.append(
                                        Finding("yaml", "error", rel, None, f"{section}.{k}.{pkey} missing: {v[pkey]}")
                                    )
            for k, p in (data.get("subtemplates") or {}).items():
                if isinstance(p, str) and not (root / p).exists():
                    findings.append(Finding("yaml", "error", rel, None, f"subtemplates.{k} missing: {p}"))
            ap = data.get("artifact_policy") or {}
            cb = ap.get("companion_blueprints") or {}
            for k, p in cb.items():
                if isinstance(p, str) and not (root / p).exists():
                    findings.append(
                        Finding("yaml", "error", rel, None, f"artifact_policy.companion_blueprints.{k} missing: {p}")
                    )
            valid_roles = {"theory", "experimental_lab", "mastery_pack", "assessment"}
            for mkey, mval in ap.items():
                if not isinstance(mval, dict) or mkey in ("companion_blueprints", "overrides"):
                    continue
                for rfield in ("bundle_members", "optional"):
                    for role in mval.get(rfield) or []:
                        if role not in valid_roles:
                            findings.append(
                                Finding("yaml", "error", rel, None, f"artifact_policy.{mkey}.{rfield} invalid role: {role!r}")
                            )

        if rel == "docs/dispatch/subject-registry.yaml" and isinstance(data, dict):
            for subj, info in (data.get("subjects") or {}).items():
                if not isinstance(info, dict):
                    continue
                for key in ("primary", "investigation", "safety"):
                    val = info.get(key)
                    if isinstance(val, str) and val.endswith(".md"):
                        # resolve relative to docs/blueprints/subjects or docs/blueprints or docs/procedures or root
                        candidates = [
                            root / val,
                            root / "docs" / val,
                            root / "docs/blueprints" / val,
                            root / "docs/blueprints/subjects" / val,
                            root / "docs/blueprints/investigations" / val,
                            root / "docs/procedures/safety" / val,
                        ]
                        if not any(c.exists() for c in candidates):
                            findings.append(
                                Finding("yaml", "error", rel, None, f"subjects.{subj}.{key} target missing: {val}")
                            )

        if rel == "docs/dispatch/policy-registry.yaml" and isinstance(data, dict):
            policies = data.get("policies")
            if not isinstance(data.get("resolution_order"), list) or not isinstance(policies, dict):
                findings.append(Finding("yaml", "error", rel, None, "missing resolution_order or policies mapping"))
            else:
                seen_ids: set[str] = set()
                prereq_refs: list[tuple[str, str]] = []
                for pname, entry in policies.items():
                    if not isinstance(entry, dict):
                        findings.append(Finding("yaml", "error", rel, None, f"policy {pname!r} must be a mapping"))
                        continue
                    pid = entry.get("id")
                    ppath = entry.get("path")
                    if not isinstance(pid, str) or pid in seen_ids:
                        findings.append(Finding("yaml", "error", rel, None, f"missing or duplicate policy id: {pid!r}"))
                    else:
                        seen_ids.add(pid)
                    if not isinstance(ppath, str) or not (root / ppath).exists():
                        findings.append(Finding("yaml", "error", rel, None, f"policy {pname!r} path missing: {ppath!r}"))
                    preg = entry.get("permissions_registry")
                    if isinstance(preg, str) and not (root / preg).exists():
                        findings.append(
                            Finding("yaml", "error", rel, None, f"policy {pname!r} permissions_registry missing: {preg}")
                        )
                    for pr in entry.get("prerequisites", []) or []:
                        if isinstance(pr, str):
                            prereq_refs.append((pname, pr))
                for pname, pr in prereq_refs:
                    if pr not in seen_ids:
                        findings.append(
                            Finding("yaml", "error", rel, None, f"policy {pname!r} references unknown prerequisite: {pr}")
                        )
                # Verify any canonical policy IDs referenced in Markdown resolve in policy-registry.yaml
                prefixes = {pid.split("-")[0] for pid in seen_ids if "-" in pid}
                if prefixes:
                    pid_pat = re.compile(r"\b(" + "|".join(sorted(prefixes)) + r")-\d{3}\b")
                    for mrel in files:
                        if not mrel.endswith(".md") or mrel.startswith(("evaluations/", "tests/")):
                            continue
                        mtext = (root / mrel).read_text(encoding="utf-8", errors="replace")
                        for hit in sorted({m.group(0) for m in pid_pat.finditer(mtext)}):
                            if hit not in seen_ids:
                                findings.append(
                                    Finding("yaml", "error", mrel, None, f"references unknown canonical policy ID: {hit}")
                                )
    return findings


def check_adapters(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    canonical_root = root / "skills"
    if not canonical_root.is_dir():
        return [Finding("adapters", "error", "skills", None, "canonical skills/ directory missing")]

    canonical_cmds = sorted(p.name for p in canonical_root.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    root_skill = root / "SKILL.md"
    if not root_skill.is_file():
        findings.append(Finding("adapters", "error", "SKILL.md", None, "root SKILL.md missing"))
    else:
        fm = _parse_frontmatter(root_skill.read_text(encoding="utf-8", errors="replace"))
        if not fm or not fm.get("name") or not fm.get("description"):
            findings.append(Finding("adapters", "error", "SKILL.md", 1, "root SKILL.md missing valid frontmatter"))

    for prefix in ADAPTER_PREFIXES:
        adir = root / prefix.rstrip("/")
        if not adir.is_dir():
            findings.append(Finding("adapters", "error", prefix, None, f"adapter directory missing: {prefix}"))
            continue
        # Compare root scriptorium wrapper with root SKILL.md if present
        wrapper_root = adir / "scriptorium/SKILL.md"
        if not wrapper_root.is_file():
            findings.append(Finding("adapters", "error", f"{prefix}scriptorium/SKILL.md", None, "root wrapper missing"))

    for cmd in canonical_cmds:
        canon_path = canonical_root / cmd / "SKILL.md"
        canon_text = canon_path.read_text(encoding="utf-8", errors="replace")
        canon_fm = _parse_frontmatter(canon_text)
        if not canon_fm or canon_fm.get("name") != cmd:
            findings.append(
                Finding("adapters", "error", f"skills/{cmd}/SKILL.md", 1, f"canonical name mismatch: {canon_fm}")
            )
            continue

        wrapper_contents: dict[str, str] = {}
        for prefix in ADAPTER_PREFIXES:
            wp = root / prefix / cmd / "SKILL.md"
            rel_wp = f"{prefix}{cmd}/SKILL.md"
            if not wp.is_file():
                findings.append(Finding("adapters", "error", rel_wp, None, f"missing adapter wrapper for {cmd}"))
                continue
            wtext = wp.read_text(encoding="utf-8", errors="replace")
            wrapper_contents[rel_wp] = wtext
            wfm = _parse_frontmatter(wtext)
            if not wfm or wfm.get("name") != cmd:
                findings.append(Finding("adapters", "error", rel_wp, 1, f"wrapper frontmatter name mismatch for {cmd}"))
            elif wfm.get("description") != canon_fm.get("description"):
                findings.append(
                    Finding("adapters", "error", rel_wp, 1, f"description drift vs skills/{cmd}/SKILL.md")
                )
        if len(set(wrapper_contents.values())) > 1:
            findings.append(
                Finding(
                    "adapters",
                    "warning",
                    f".agents/skills/{cmd}/SKILL.md",
                    None,
                    f"platform wrappers for {cmd} are not byte-identical",
                )
            )
    return findings


def check_dependencies(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    # Build directed markdown link graph across core/ and SKILL.md to surface cycle candidates as warnings
    graph: dict[str, set[str]] = defaultdict(set)
    core_files = ["SKILL.md", "router.md"] + sorted(
        p.relative_to(root).as_posix() for p in (root / "core").glob("*.md") if p.is_file()
    )
    for rel in core_files:
        p = root / rel
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for line_no, raw_tgt in _iter_markdown_links(text):
            if raw_tgt.startswith(("http://", "https://", "mailto:", "#")) or "<" in raw_tgt:
                continue
            path_part = unquote(raw_tgt.split("#", 1)[0])
            resolved = (root / Path(rel).parent / path_part).resolve()
            try:
                rel_tgt = resolved.relative_to(root.resolve()).as_posix()
            except ValueError:
                continue
            if not resolved.exists():
                findings.append(Finding("dependencies", "error", rel, line_no, f"missing dependency target: {raw_tgt}"))
            elif rel_tgt in core_files and rel_tgt != rel:
                graph[rel].add(rel_tgt)

    # Detect 2-cycles as informational/warning cross-references
    seen_pairs: set[tuple[str, str]] = set()
    for src, targets in sorted(graph.items()):
        for dst in sorted(targets):
            if src in graph.get(dst, set()):
                pair = tuple(sorted((src, dst)))
                if pair not in seen_pairs:
                    seen_pairs.add(pair)
                    findings.append(
                        Finding(
                            "dependencies",
                            "info",
                            pair[0],
                            None,
                            f"bidirectional reference between {pair[0]} and {pair[1]}",
                        )
                    )
    return findings


def run_validation(
    root: Path,
    selected_checks: list[str] | None = None,
    min_block_lines: int = 3,
) -> dict[str, Any]:
    files = _discover_files(root)
    all_checks = ["duplicates", "blocks", "links", "anchors", "references", "json", "yaml", "adapters", "dependencies", "evaluation"]
    checks = all_checks if not selected_checks or "all" in selected_checks else selected_checks

    findings: list[Finding] = []
    if "duplicates" in checks:
        findings.extend(check_duplicates(root, files))
    if "blocks" in checks:
        findings.extend(check_blocks(root, files, min_block_lines=min_block_lines))
    if "links" in checks and "anchors" in checks:
        findings.extend(check_links_and_anchors(root, files, mode="both"))
    elif "links" in checks:
        findings.extend(check_links_and_anchors(root, files, mode="links"))
    elif "anchors" in checks:
        findings.extend(check_links_and_anchors(root, files, mode="anchors"))
    if "references" in checks:
        findings.extend(check_bare_references(root, files))
    if "json" in checks:
        findings.extend(check_json_integrity(root, files))
    if "yaml" in checks:
        findings.extend(check_yaml_integrity(root, files))
    if "adapters" in checks:
        findings.extend(check_adapters(root))
    if "dependencies" in checks:
        findings.extend(check_dependencies(root))
    if "evaluation" in checks and (root / "evaluations/cases/cases.yaml").is_file():
        tools_dir = str(Path(__file__).resolve().parent)
        if tools_dir not in sys.path:
            sys.path.insert(0, tools_dir)
        import evaluate as ev  # local import avoids circular import at module load
        for err in ev.validate_evaluation_definitions(root):
            findings.append(Finding("evaluation", "error", "evaluations/cases/cases.yaml", None, err))

    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]
    infos = [f for f in findings if f.severity == "info"]
    return {
        "root": str(root),
        "checks": checks,
        "summary": {
            "files_scanned": len(files),
            "errors": len(errors),
            "warnings": len(warnings),
            "info": len(infos),
        },
        "findings": [asdict(f) for f in findings],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Scriptorium repository integrity (read-only).")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="Repository root.")
    parser.add_argument(
        "--check",
        nargs="+",
        default=["all"],
        choices=["all", "duplicates", "blocks", "links", "anchors", "references", "json", "yaml", "adapters", "dependencies", "evaluation"],
        help="Checks to run.",
    )
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format.")
    parser.add_argument("--min-block-lines", type=int, default=3, help="Minimum consecutive lines for block duplicates.")
    args = parser.parse_args(argv)

    result = run_validation(args.root.resolve(), selected_checks=args.check, min_block_lines=args.min_block_lines)
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        s = result["summary"]
        print(
            f"Scanned {s['files_scanned']} files | errors={s['errors']} warnings={s['warnings']} info={s['info']}"
        )
        for f in result["findings"]:
            loc = f"{f['path']}:{f['line']}" if f["line"] is not None else f["path"]
            print(f"[{f['severity'].upper()}] ({f['check']}) {loc} - {f['message']}")

    return 1 if result["summary"]["errors"] > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
