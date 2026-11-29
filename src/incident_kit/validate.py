from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REQUIRED_SECTIONS = (
    "Summary",
    "Impact",
    "Timeline",
    "Root Cause",
    "Contributing Factors",
    "Resolution",
    "Corrective Actions",
    "Lessons Learned",
)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
PLACEHOLDER_RE = re.compile(
    r"\[(?:fill\s*in|todo|tbd|insert|placeholder)[^\]]*\]|\bTODO\b|\bTBD\b",
    re.IGNORECASE,
)
SAMPLE_MARK_RE = re.compile(r"\b(SAMPLE|FICTIONAL|TEMPLATE|WORKED EXAMPLE)\b", re.IGNORECASE)


@dataclass
class Finding:
    path: Path
    level: str  # error or warning
    message: str


def headings(text: str) -> list[str]:
    found: list[str] = []
    for line in text.splitlines():
        match = HEADING_RE.match(line)
        if match:
            found.append(match.group(2).strip())
    return found


def normalize(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def missing_sections(text: str) -> list[str]:
    present = {normalize(title) for title in headings(text)}
    missing = []
    for section in REQUIRED_SECTIONS:
        if normalize(section) not in present:
            missing.append(section)
    return missing


def check_document(path: Path, require_sample_mark: bool = False, strict: bool = False) -> list[Finding]:
    findings: list[Finding] = []
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        findings.append(Finding(path, "error", "file is empty"))
        return findings
    for section in missing_sections(text):
        findings.append(Finding(path, "error", f"missing required section: {section}"))
    if require_sample_mark and not SAMPLE_MARK_RE.search(text):
        findings.append(
            Finding(
                path,
                "error",
                "example documents must be marked SAMPLE, FICTIONAL, TEMPLATE, or WORKED EXAMPLE",
            )
        )
    placeholders = PLACEHOLDER_RE.findall(text)
    if placeholders:
        level = "error" if strict else "warning"
        unique = ", ".join(sorted(set(p.strip() for p in placeholders)))
        findings.append(Finding(path, level, f"unresolved placeholders: {unique}"))
    return findings


def iter_markdown(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(sorted(path.rglob("*.md")))
        elif path.is_file():
            files.append(path)
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate-rca",
        description="Check that RCA or postmortem Markdown files include the required sections.",
    )
    parser.add_argument("paths", nargs="+", type=Path, help="Files or directories to check.")
    parser.add_argument(
        "--require-sample-mark",
        action="store_true",
        help="Fail if a document is not marked as a sample, template, or fictional example.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat unresolved TODO/TBD placeholders as errors.",
    )
    parser.add_argument(
        "--warnings-as-errors",
        action="store_true",
        help="Exit non-zero on warnings as well as errors.",
    )
    args = parser.parse_args(argv)

    files = iter_markdown(args.paths)
    if not files:
        print("no Markdown files found", file=sys.stderr)
        return 2

    findings: list[Finding] = []
    for path in files:
        findings.extend(
            check_document(path, require_sample_mark=args.require_sample_mark, strict=args.strict)
        )

    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]
    for finding in findings:
        print(f"{finding.level.upper()}: {finding.path}: {finding.message}")
    if not findings:
        print(f"OK: {len(files)} document(s) passed")
        return 0
    if errors or (args.warnings_as_errors and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
