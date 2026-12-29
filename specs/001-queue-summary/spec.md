# Read-only handoff summary
As an operator I need to see pending work across all ten roles without opening or acknowledging individual messages.

- FR-001 SHALL show every configured recipient, including those with zero pending items.
- FR-002 SHALL count queued items only, excluding cancelled and acknowledged offers.
- FR-003 SHALL disclose no reference, message identifier, sender history or decision data and leave the ledger unchanged.
- FR-004 SHALL reject inconsistent records before presenting counts.

## Clarifications
Only local console output is needed. Empty queues are valid. This feature does not identify or dispatch agents. Status is a point-in-time snapshot. There are no outstanding product decisions.
