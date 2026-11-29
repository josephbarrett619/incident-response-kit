# Root cause analysis (template)

Fill in every section. If something is still unknown, write "unknown" and what would be needed to learn it. Do not invent metrics, customer counts, or dollar figures.

If this document is a drill, lab write-up, or worked example, say that at the top with the word SAMPLE, FICTIONAL, or TEMPLATE.

- Incident ID:
- Severity:
- Date of incident:
- Date of this RCA:
- Author:
- Reviewers:
- Status: draft / in review / accepted

## Summary

A short, plain-language account of what happened, how it was found, and how it was resolved.

## Impact

- User or business impact, described only with facts you have
- Duration (detected, mitigated, resolved)
- Systems, sites, or components affected
- Whether data loss, hardware risk, or a safety issue was involved

## Timeline

All times with a timezone. Include detection, pages, key findings, recovery actions, mitigation, and close.

| Time | Event |
| --- | --- |
|  |  |

## Root Cause

The condition that, if it had not been present, would have prevented this incident. Be specific. "Human error" is not a root cause; say what in the design, process, or tooling allowed the error to matter.

## Contributing Factors

Conditions that made the incident more likely, harder to detect, or harder to fix (for example: missing monitors, an unclear runbook, a delayed dispatch, a change that reduced spare capacity).

## Resolution

What restored service, who did it, and how you verified it. Include any temporary workarounds that are still in place.

## Corrective Actions

Each action needs an owner, a due date, and a way to tell that it is done. Separate immediate fixes from longer-term work.

| Action | Owner | Due date | Status | Done when |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Lessons Learned

What to keep doing, what to change, and what you would want the next on-call engineer to know. No blame.
