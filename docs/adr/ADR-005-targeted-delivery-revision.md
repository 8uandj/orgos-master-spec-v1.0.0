# ADR-005: Targeted Revision of Pending Deliveries

## Status

Accepted by the Human Owner through “chốt A với các quy tắc này”, following the targeted-revision proposal in the project conversation.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

ADR-004 allows the owner to request changes to a delivery awaiting acceptance. Repeating an entire workflow for every correction can waste previously valid work. Targeted revision requires explicit history, impact assessment and renewed review.

## Decision

1. Revise affected work within the existing Task and, where present, WorkflowRun. Record new attempts for revised tasks and new versions of changed artifacts.
2. Preserve the previous delivery and owner feedback for traceability.
3. Recheck downstream results that may be affected by the changes. Preserve unaffected work when its validity is established.
4. The owner's change request permits in-scope corrections to proceed within the approved limits. Scope expansion, additional functionality, budget increases or additional permissions require renewed approval under ADR-003; sensitive actions retain their applicable approval requirements.
5. If impact cannot be established confidently, broaden verification within authorized limits or present a rerun proposal to the owner. Uncertainty does not permit automatic scope or budget expansion.
6. Every revision passes the required checks and reviews and returns to pending owner acceptance. Revision rounds and resources remain bounded by the approved plan or standalone-task work description.

## Consequences

Task and WorkflowRun identities remain stable while revision history and artifact versions preserve prior evidence. Dependency impact and evidence freshness become explicit contract concerns. This decision covers deliveries awaiting acceptance; it does not define reopening work already accepted by the owner.

Exact lifecycle transitions, delivery revision identifiers, invalidation rules, concurrency guards and numeric revision limits remain contract work. MC-002, MC-003, MC-004, MC-008 and MC-014 remain incomplete; bootstrap remains blocked.

## Alternatives Considered

- **Targeted revision (selected):** preserves valid work and reduces repeated execution, with more demanding impact and evidence tracking.
- **New full WorkflowRun for every correction:** simpler separation of complete runs, with repeated cost and unnecessary work for local changes.

## References

- [ADR-001](ADR-001-task-and-workflow-run.md)
- [ADR-003](ADR-003-l1-plan-approval.md)
- [ADR-004](ADR-004-l1-final-delivery-acceptance.md)
- [Runtime](../specifications/ARP-001.md)
- TSK-002, TSK-007 and TSK-009 in [requirements](../../backlog/requirements.yaml).
