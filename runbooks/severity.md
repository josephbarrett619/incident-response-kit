# Severity definitions (template)

These definitions are a starting point for a lab or a small team. Adjust the impact examples to match the service you actually run. They are not a record of any employer's policy.

| Severity | When to use it | Initial response |
| --- | --- | --- |
| P1 | Customer-facing or production service is down, data is at risk, or a safety/environmental condition can take a site offline. | Immediate page. Open a bridge. Name an incident commander. Start the P1 runbook. |
| P2 | Major degradation: a significant function is broken, or a workaround is painful and incomplete. | Page the on-call engineer. Open a bridge if the issue is spreading or unclear. |
| P3 | Limited impact, a workaround exists, or a single non-critical component is failed. | Work in the ticket queue during business hours unless it is escalating. |
| P4 | Cosmetic issues, requests, or work that can wait for the next change window. | Standard ticket process. |

Reassess severity as soon as impact is clearer. Raising severity is appropriate when:

- The blast radius is larger than first reported
- A workaround failed
- A physical condition (power, cooling, water) is still moving in the wrong direction

Lower severity only when impact has actually dropped, not because the team is tired.
