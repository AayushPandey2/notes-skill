#!/usr/bin/env python3
"""Validate Obsidian note bundles or single files against deny rules and structural checks."""
import argparse
import json
import re
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RULES = REPO_ROOT / "config" / "deny-rules.json"


class UniqueKeyLoader(yaml.SafeLoader):
    """YAML SafeLoader that raises on duplicate mapping keys."""


def _construct_mapping_no_dupes(loader, node, deep=False):
    mapping = {}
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


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_mapping_no_dupes,
)


def load_rules(rules_path: Path):
    """Load deny rules JSON from explicit path or repo-root fallback."""
    candidate = rules_path
    if not candidate.exists() and not candidate.is_absolute():
        repo_candidate = REPO_ROOT / rules_path
        if repo_candidate.exists():
            candidate = repo_candidate
    if not candidate.exists():
        raise FileNotFoundError(f"Deny rules file not found: {rules_path}")
    data = json.loads(candidate.read_text(encoding="utf-8"))
    compiled = []
    for entry in data.get("denied_note_patterns", []):
        compiled.append(
            {
                "id": entry["id"],
                "regex": re.compile(entry["regex"]),
                "reason": entry["reason"],
            }
        )
    return {
        "denied_file_extensions": {ext.lower() for ext in data.get("denied_file_extensions", [])},
        "denied_note_patterns": compiled,
    }


def _check_raster_bytes(image: Path) -> bool:
    raw = image.read_bytes()
    return (
        raw.startswith(b"\x89PNG\r\n\x1a\n")
        or raw.startswith(b"\xff\xd8\xff")
        or (raw[:4] == b"RIFF" and raw[8:12] == b"WEBP")
    )


def inspect(target: Path, rules_path: Path = DEFAULT_RULES, complete_only: bool = False):
    rules = load_rules(rules_path)
    denied_exts = rules["denied_file_extensions"]
    denied_patterns = rules["denied_note_patterns"]

    if target.is_file():
        suffix = target.suffix.lower()
        if suffix not in denied_exts and suffix != ".md":
            return {
                "target": str(target),
                "files": 0,
                "findings": [],
                "artifacts": [],
                "educational_quality": "not inferred; requires independent artifact review",
            }
        base_dir = target.parent
        all_files = [target]
    else:
        base_dir = target
        all_files = sorted(
            p
            for p in target.rglob("*")
            if p.is_file()
            and (p.suffix.lower() == ".md" or p.suffix.lower() in denied_exts)
            and (not complete_only or (p.parent / "evaluation-plan.json").exists())
        )

    md_files = [p for p in all_files if p.suffix.lower() == ".md"]
    findings = []
    stats = []

    def defect(p: Path, rule: str, line: int, reason: str):
        try:
            rel = str(p.relative_to(base_dir))
        except ValueError:
            rel = str(p)
        findings.append({"file": rel, "rule": rule, "line": line, "reason": reason})

    for p in all_files:
        if p.suffix.lower() in denied_exts:
            defect(p, "DENIED-EXTENSION", 1, f"Denied file extension: {p.suffix.lower()}")
            continue

        try:
            text = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            defect(p, "utf8", 1, f"Invalid UTF-8 byte sequence: {exc}")
            continue

        if "\ufffd" in text:
            defect(p, "utf8", 1, "Replacement character U+FFFD found")

        lines = text.splitlines()
        data = {}

        for offset, char in enumerate(text):
            if ord(char) < 32 and char not in "\n\t":
                defect(
                    p,
                    "control-character",
                    text.count("\n", 0, offset) + 1,
                    f"Raw C0 control character U+{ord(char):04X}",
                )

        if not text.startswith("---\n"):
            defect(p, "frontmatter", 1, "Missing line-one YAML frontmatter")
            body_start = 1
        else:
            parts = text.split("---", 2)
            if len(parts) < 3:
                defect(p, "frontmatter", 1, "Unclosed YAML frontmatter block")
                body_start = 1
            else:
                try:
                    data = yaml.load(parts[1], Loader=UniqueKeyLoader)
                    if not isinstance(data, dict):
                        raise ValueError("Frontmatter must be a YAML mapping")
                except Exception as exc:
                    defect(p, "frontmatter", 1, str(exc))
                body_start = parts[0].count("\n") + parts[1].count("\n") + 2

        fence = None
        math_open = False
        questions = 0
        answers = 0
        h1_count = 0
        prev_heading_level = 0
        seen_headings = set()

        for n, line in enumerate(lines, 1):
            if n <= body_start and text.startswith("---\n"):
                continue

            stripped = re.sub(r"^(?:> ?)+", "", line).strip()
            fence_match = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
            if fence_match:
                if fence is None:
                    for pat in denied_patterns:
                        if pat["id"] == "NO-OBSIDIAN-PLUGINS" and pat["regex"].search(stripped):
                            defect(p, pat["id"], n, pat["reason"])
                    fence = fence_match[1]
                elif fence_match[1][0] == fence[0] and len(fence_match[1]) >= len(fence):
                    fence = None
                continue

            if fence:
                continue

            if stripped == "$$":
                math_open = not math_open
            elif "$$" in stripped:
                if stripped.count("$$") % 2:
                    defect(p, "display-math", n, "Display math delimiter $$ must sit on its own line")
                elif r"\qquad" in stripped:
                    defect(p, "display-math", n, "Horizontal \\qquad packing inside single-line $$ block; place one formula per line")
            elif math_open and r"\qquad" in stripped and not stripped.lstrip().startswith("&\\qquad"):
                if stripped.count("=") >= 2 or ("," in stripped or ";" in stripped):
                    defect(p, "display-math", n, "Horizontal \\qquad multi-equation packing is prohibited; place one formula per line")
            if math_open and re.search(r"\\boxed\{[^{}]*&", stripped):
                defect(p, "display-math", n, "Alignment tab '&' inside \\boxed{...} breaks KaTeX; wrap only RHS in \\boxed{}")
            if math_open and re.search(r"\\boxed\{\s*(?:=|\\approx|\\le|\\ge|<|>)", stripped):
                defect(p, "display-math", n, "Relational operator inside \\boxed{...}; place operator outside the box")

            heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if heading_match:
                level = len(heading_match[1])
                heading_text = heading_match[2].strip()
                if level == 1:
                    h1_count += 1
                if prev_heading_level and level > prev_heading_level + 1:
                    defect(
                        p,
                        "heading-hierarchy",
                        n,
                        f"Skipped heading level H{prev_heading_level} to H{level}",
                    )
                prev_heading_level = level
                key = heading_text.lower()
                if key in seen_headings:
                    defect(p, "duplicate-heading", n, f"Duplicate heading: {heading_text}")
                seen_headings.add(key)

            inline_stripped = re.sub(r"(`+).*?\1", "", line)
            if r"\$" in inline_stripped:
                defect(p, "currency-math", n, "Escaped currency '\\$' collides with LaTeX math delimiters; use ISO codes like 'USD 100' or words")
            if not math_open:
                for span in re.finditer(r"(?<!\\)\$([^\n$]+?)(?<!\\)\$", inline_stripped):
                    if re.search(r"(?:\b[a-z]{2,}\s+){4,}[a-z]{2,}", re.sub(r"\\[a-zA-Z]+\{[^}]*\}", "", span[1])):
                        defect(p, "currency-math", n, "Inline math span contains 5+ prose words (probable unescaped currency '$' collision)")
            for pat in denied_patterns:
                raw_ids = {"NO-HEADING-LATEX", "NO-HEADING-DUNDER", "NO-OBSIDIAN-PLUGINS", "NO-INTERNAL-LEAK"}
                target_line = line if pat["id"] in raw_ids else inline_stripped
                if pat["regex"].search(target_line):
                    defect(p, pat["id"], n, pat["reason"])

            if re.match(r"^\s*>\s*>\s*\[!", line):
                defect(p, "callout-nesting", n, "Nested callout syntax (> > [!) breaks rendering; place [!success]- Answer as a top-level sibling")
            if re.search(r"\[!success\]-", line):
                answers += 1
            if re.match(r"^(?:\*\*)?Q\d+[.:]", stripped):
                questions += 1

            image_targets = [m[1].split("|")[0] for m in re.finditer(r"!\[\[([^]]+)\]\]", inline_stripped)]
            image_targets += [m[1] for m in re.finditer(r"!\[[^]]*\]\(([^)]+)\)", inline_stripped)]
            for img_target in image_targets:
                if re.match(r"https?://", img_target):
                    continue
                clean_target = img_target.split("#")[0]
                if not clean_target:
                    continue
                image = p.parent / clean_target
                if not image.exists() and not target.is_file():
                    matches = list(base_dir.rglob(Path(clean_target).name))
                    image = matches[0] if len(matches) == 1 else image
                if not image.exists():
                    defect(p, "asset", n, f"Missing local asset {clean_target}")
                elif image.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} and not _check_raster_bytes(image):
                    defect(p, "asset", n, f"Invalid raster magic bytes for {clean_target}")

            for match in re.finditer(r"(?<!!)\[\[([^]]+)\]\]", inline_stripped):
                wl_target = match[1].split("|")[0].split("#")[0].strip()
                if not wl_target:
                    continue
                candidate = wl_target if wl_target.endswith(".md") else f"{wl_target}.md"
                local = p.parent / candidate
                matches = [f for f in md_files if f.name == Path(candidate).name]
                if not local.exists() and len(matches) != 1:
                    defect(p, "wikilink", n, f"Unresolved or ambiguous wikilink {wl_target}")

        if h1_count != 1:
            defect(p, "h1", 1, f"Expected 1 H1 heading, found {h1_count}")
        if fence:
            defect(p, "code-fence", len(lines), "Unclosed code fence")
        if math_open:
            defect(p, "display-math", len(lines), "Unclosed display math block")

        try:
            rel_stat = str(p.relative_to(base_dir))
        except ValueError:
            rel_stat = str(p)
        stats.append(
            {
                "file": rel_stat,
                "words": len(text.split()),
                "questions_detected": questions,
                "collapsed_answers": answers,
                "frontmatter": data,
            }
        )

    return {
        "target": target.name,
        "files": len(all_files),
        "findings": findings,
        "artifacts": stats,
        "educational_quality": "not inferred; requires independent artifact review",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path, help="Directory or file path to validate")
    parser.add_argument("--rules", type=Path, default=DEFAULT_RULES, help="Path to deny-rules.json")
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    parser.add_argument("--complete-only", action="store_true")
    args = parser.parse_args()

    result = inspect(args.target, args.rules, args.complete_only)
    if args.target.is_dir() and not result["files"]:
        raise SystemExit("No educational artifacts found")
    serialized = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    summary = {k: result[k] for k in ["target", "files", "findings", "educational_quality"]}
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    raise SystemExit(bool(result["findings"]))
