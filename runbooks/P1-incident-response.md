# P1 incident response runbook (template)

Use this runbook for a P1 as defined in `severity.md`. It is a personal lab template for practice and interviews, not a description of any employer's process.

## Goals, in order

1. Protect people and hardware.
2. Stop the bleeding (contain impact).
3. Restore service.
4. Preserve enough evidence for a later RCA.
5. Communicate clearly, then follow up with a written review.

Do not start a root-cause debate while the site or service is still failing.

## Roles

One person may hold more than one role on a small team. Say so out loud.

| Role | Responsibility |
| --- | --- |
| Incident commander (IC) | Runs the process, not necessarily the technical fix. Sets severity, keeps the bridge on task, calls for help, and decides when the incident is mitigated. |
| Technical lead | Directs investigation and recovery actions. Assigns work. Says when a change is safe to try. |
| Communications | Writes status updates for stakeholders. Does not invent numbers or promises. |
| Scribe | Keeps a timeline: who did what, at what time, and what changed. |

If you are the first person to notice the issue, you are the IC until you hand it off.

## First 15 minutes

1. Confirm the report with a second signal if you can (a second monitor, a second site, a direct check). Do not wait for a perfect picture before paging.
2. Open or join the bridge. State your name, what you see, and that this is a P1.
3. Name the IC, technical lead, and scribe. If you are alone, say that and start the timeline anyway.
4. Identify impact: what is down, who is affected, and whether the condition is still getting worse.
5. If this is a physical environmental issue (temperature, humidity, power, water, smoke):
   - Check remote environmental monitors and any camera or BMS view you have
   - Page facilities or the site contact immediately
   - Do not delay a dispatch while you keep looking at graphs
6. Start a working document from `templates/incident-ticket.md` and paste the initial timeline into it.
7. Send a first status update. It can be short: severity, impact, what is underway, and when the next update will arrive.

## Bridge hygiene

- One person speaks at a time. The IC queues questions.
- Investigation happens on the bridge or is reported back quickly. Side chats without a recap create split-brain.
- Every change is announced before it is made: who, what host or component, and what success or rollback looks like.
- If a step needs a change record, the IC assigns someone to open it. Do not block emergency containment on paperwork, but do record the action.

A suggested agenda is in `templates/bridge-agenda.md`.

## Investigation outline

Work from symptoms to systems, not from a favorite theory.

1. What is the user-visible or site-visible symptom right now?
2. When did it start, and what changed near that time (deploy, change, maintenance, weather, power)?
3. What is still healthy? That narrows the blast radius.
4. Which monitors, logs, or consoles can confirm or reject the current hypothesis in the next few minutes?
5. If the issue is a failed node or host, use the standard recover path for that platform (restart, failover, re-kick, reimage) only after you have captured the evidence you will need later.

Capture before you destroy:

- Recent alert history and graphs
- Hardware or iDRAC/BMC health if this is a physical host
- A snapshot of relevant logs
- The current change window and any in-flight work

## Recovery and mitigation

Prefer the reversible action that reduces impact now. Write down:

- The action
- The expected result
- The rollback
- Who will check that it worked

The IC calls mitigation only when impact has actually dropped and is stable, not when a fix has merely been started.

## Handoff and close

- If the incident crosses a shift, the outgoing IC gives a 5-minute brief: impact, actions taken, current hypothesis, and open risks.
- When mitigated, leave the bridge up for a short watch period if the failure mode could bounce back (thermal, flapping, partial failover).
- Schedule the RCA. Use `templates/rca.md`. Aim to write it while the timeline is fresh.
- File any follow-up work as corrective actions with owners and due dates.

## After the incident

The P1 is not done at mitigation. Complete:

- [ ] Timeline cleaned up and attached to the ticket
- [ ] RCA draft started from the template
- [ ] Customer or stakeholder close-out sent, if applicable
- [ ] Corrective actions opened, not just listed in chat
