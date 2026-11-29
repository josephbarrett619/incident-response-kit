# incident-response-kit

Personal lab templates for incident response: a P1 runbook, ticket and RCA forms, an incident commander checklist, and a small validator that checks whether an RCA has the required sections.

A fictional worked example is included so the RCA template can be seen filled in. That example is marked SAMPLE / FICTIONAL. It is not a real production incident and is not associated with any employer.

## What is in this repository

| Path | Purpose |
| --- | --- |
| `runbooks/severity.md` | Starting definitions for P1 to P4 |
| `runbooks/P1-incident-response.md` | P1 runbook: roles, first 15 minutes, bridge hygiene, recovery, close |
| `checklists/p1-commander.md` | Short IC checklist |
| `templates/incident-ticket.md` | Working document to open at the start of an incident |
| `templates/bridge-agenda.md` | Agenda the IC can read on the bridge |
| `templates/status-update.md` | Stakeholder update |
| `templates/rca.md` | Root cause analysis template |
| `examples/SAMPLE-lab-cooling-postmortem.md` | Fictional worked example |
| `src/incident_kit/validate.py` | Checks that required RCA sections are present |

Required RCA sections are: Summary, Impact, Timeline, Root Cause, Contributing Factors, Resolution, Corrective Actions, and Lessons Learned.

## Quick start

Python 3.11 or newer:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
validate-rca templates/rca.md
validate-rca --require-sample-mark examples
pytest
```

`validate-rca` exits `0` when required sections are present, `1` when a document is missing a section, and `2` when no Markdown files are found.

Use `--require-sample-mark` on example documents so a worked incident cannot be mistaken for a real report. Use `--strict` to fail on unresolved `TODO` or `TBD` placeholders.

Templates are allowed to contain empty tables and prompts. The example in `examples/` is written as a complete report.

## How to use the templates

1. At detection, copy `templates/incident-ticket.md` into your tracker and start the timeline.
2. Follow `runbooks/P1-incident-response.md` and the commander checklist.
3. After mitigation, fill in `templates/rca.md` while the timeline is fresh.
4. Run `validate-rca` before you circulate the draft.

Adapt the wording to your team. Severity examples, notification lists, and tooling will differ by environment.

## License

MIT. See `LICENSE`.
