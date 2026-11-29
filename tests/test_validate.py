from __future__ import annotations

from pathlib import Path

import pytest

from incident_kit.validate import check_document, headings, main, missing_sections

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "SAMPLE-lab-cooling-postmortem.md"
TEMPLATE = ROOT / "templates" / "rca.md"


def test_example_has_all_required_sections():
    assert missing_sections(EXAMPLE.read_text()) == []
    findings = check_document(EXAMPLE, require_sample_mark=True)
    errors = [f for f in findings if f.level == "error"]
    assert errors == []


def test_template_has_required_headings():
    assert missing_sections(TEMPLATE.read_text()) == []


def test_example_is_clearly_marked_fictional():
    text = EXAMPLE.read_text()
    assert "FICTIONAL" in text
    assert "SAMPLE" in text
    assert "not a record of a real production event" in text.lower() or "not a record of a real production event" in text


def test_missing_section_is_an_error(tmp_path):
    path = tmp_path / "incomplete.md"
    path.write_text("# Summary\n\nHello\n")
    findings = check_document(path)
    messages = [f.message for f in findings if f.level == "error"]
    assert any("Root Cause" in message for message in messages)
    assert any("Timeline" in message for message in messages)


def test_require_sample_mark(tmp_path):
    body = "\n\n".join(
        f"## {section}\n\nNotes."
        for section in (
            "Summary",
            "Impact",
            "Timeline",
            "Root Cause",
            "Contributing Factors",
            "Resolution",
            "Corrective Actions",
            "Lessons Learned",
        )
    )
    path = tmp_path / "unmarked.md"
    path.write_text(body + "\n")
    findings = check_document(path, require_sample_mark=True)
    assert any("must be marked" in f.message for f in findings)


def test_strict_placeholders(tmp_path):
    text = EXAMPLE.read_text() + "\n\nTODO: add graph screenshots\n"
    path = tmp_path / "placeholders.md"
    path.write_text(text)
    warnings = check_document(path, require_sample_mark=True, strict=False)
    assert any(f.level == "warning" and "TODO" in f.message for f in warnings)
    errors = check_document(path, require_sample_mark=True, strict=True)
    assert any(f.level == "error" and "TODO" in f.message for f in errors)


def test_cli_accepts_example():
    assert main([str(EXAMPLE), "--require-sample-mark"]) == 0


def test_cli_rejects_empty_dir(tmp_path):
    assert main([str(tmp_path)]) == 2


def test_headings_parse_hashes():
    titles = headings("# Title\n\n## Root Cause\n\n### Nested\n")
    assert titles == ["Title", "Root Cause", "Nested"]


def test_runbooks_exist():
    expected = [
        ROOT / "runbooks" / "P1-incident-response.md",
        ROOT / "runbooks" / "severity.md",
        ROOT / "checklists" / "p1-commander.md",
        ROOT / "templates" / "incident-ticket.md",
        ROOT / "templates" / "bridge-agenda.md",
        ROOT / "templates" / "status-update.md",
    ]
    for path in expected:
        assert path.is_file(), path
        assert path.stat().st_size > 100
