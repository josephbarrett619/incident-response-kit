# SAMPLE / FICTIONAL worked example: lab rack cooling failure

This document is a **FICTIONAL worked example** of the RCA template. It describes a made-up home-lab incident so the template can be shown filled in. It is not a record of a real production event, and it is not associated with any employer.

- Incident ID: SAMPLE-INC-001
- Severity: P1 (lab)
- Date of incident: 2026-10-17
- Date of this RCA: 2026-10-18
- Author: Joseph Barrett
- Reviewers: n/a (worked example)
- Status: accepted (example)

## Summary

On 17 October 2026, the inlet temperature on a personal lab rack in San Diego rose above the critical threshold after a portable air conditioner stopped running. The condition was noticed from remote temperature readings, a local P1 was declared for the lab, the workload on the three lab hosts was stopped, and the unit was restarted after a tripped outlet was reset. No production customer service was involved. This write-up exists only to show a complete RCA.

## Impact

- User or business impact: none outside the personal lab. Three lab hosts were powered down as a precaution. A scheduled weekend lab exercise was delayed by about two hours.
- Duration: the inlet crossed the warning threshold at 14:12 Pacific; the critical threshold at 14:27 Pacific; workloads were stopped at 14:36 Pacific; cooling was restored at 14:51 Pacific; hosts were powered back on at 15:20 Pacific after the inlet had been stable below 24 C.
- Systems, sites, or components affected: lab rack A (three small form-factor hosts, one PDU, one portable air conditioner used as the only cooling source for the closet).
- Whether data loss, hardware risk, or a safety issue was involved: no data loss. Hardware was at risk if the temperature had kept climbing; the hosts were shut down before they reached their own thermal trip points. There was no smoke or water.

## Timeline

Times are in America/Los_Angeles (Pacific).

| Time | Event |
| --- | --- |
| 14:12 | Lab inlet sensor lab-rack-a-inlet crossed the 27 C warning threshold. |
| 14:19 | A second poll confirmed the rise. Outlet temperature was also climbing. |
| 14:27 | Inlet crossed the 32 C critical threshold. |
| 14:30 | I declared a lab P1, started this timeline, and checked the second sensor and a room thermometer as a confirming signal. |
| 14:36 | Lab virtual machines were shut down cleanly, then the three hosts were powered off to protect hardware. |
| 14:41 | On site, the portable air conditioner was dark. The shared outlet had tripped. The closet door had been left mostly closed, so heat was collecting. |
| 14:51 | The outlet was reset, the air conditioner started, and the closet door was propped open. Inlet temperature began to fall. |
| 15:20 | Inlet had been stable near 23 C. Hosts were powered back on and the lab workloads were started. |
| 15:45 | Watch period ended. Lab P1 closed. |

## Root Cause

The lab closet had a single cooling unit on a shared outlet, and a tripped outlet stopped that unit. There was no independent power path and no alert that the air conditioner itself was off, only temperature sensors that showed the result after the room had already started to heat up.

## Contributing Factors

- The air conditioner and a small PDU were on the same circuit, so a trip took out cooling.
- The closet door was closed, which reduced airflow once cooling stopped.
- There was no remote power or "unit running" check on the air conditioner, so the first signal was rising temperature rather than "cooling stopped."
- The lab had temperature thresholds, but it did not yet have a written step for when to power down hardware, so that decision was made in the moment.

## Resolution

Lab workloads and hosts were powered off to protect hardware. The tripped outlet was reset, the air conditioner was confirmed running, and the closet door was opened for airflow. Hosts were returned to service only after the inlet temperature had been stable in a normal range. A watch period followed to make sure the circuit did not trip again.

## Corrective Actions

| Action | Owner | Due date | Status | Done when |
| --- | --- | --- | --- | --- |
| Move the air conditioner to its own circuit, separate from the lab PDU | Joseph Barrett | 2026-10-24 | open (example) | Unit stays on if the PDU is unplugged or overloaded |
| Add a simple "cooling running" check (current draw or exhaust-air sensor) to the lab monitor | Joseph Barrett | 2026-11-07 | open (example) | Alert fires when the unit stops, not only when the room is already hot |
| Write a one-page lab thermal rundown: warning vs critical, when to stop workloads, and when to power off hosts | Joseph Barrett | 2026-10-24 | open (example) | The page is checked into this repository and used in a short drill |
| Label the circuit and test that the breaker rating matches the actual load | Joseph Barrett | 2026-10-24 | open (example) | Measured load is recorded and is below the breaker rating with headroom |

## Lessons Learned

- A temperature alert is a lagging signal. For a closet lab, watching whether cooling is actually running would have given more time.
- Powering off lab hosts early was the right call. Hardware is harder to replace than a postponed exercise.
- Writing the shutdown threshold down ahead of time would have made the first fifteen minutes faster.
- This example is intentionally small. The same shape applies to a larger site: confirm the signal, contain the risk to hardware, dispatch someone to the physical cause, and do not wait for a perfect root cause before you act.
