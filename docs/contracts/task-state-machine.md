# task-state-machine
Status: proposed / incomplete.

Accepted failure policy ([ADR-006](../adr/ADR-006-workflow-branch-failure.md)): after authorized retries are exhausted, block tasks dependent on the failed result; independent branches with valid inputs may continue within approved limits. Required missing outputs prevent workflow completion. A plan may select whole-workflow stop. Permission/safety/uncertain-effect issues stop the potentially affected scope, or the whole run if impact cannot be bounded. Detailed state transitions remain unresolved.

Accepted revision constraint ([ADR-005](../adr/ADR-005-targeted-delivery-revision.md)): owner change requests on pending deliveries preserve Task/WorkflowRun identity, revise affected work and return the delivery for owner acceptance after required checks/reviews. Preserve prior deliveries and feedback. Detailed transitions, downstream invalidation and terminal-work reopening remain unresolved.

Accepted constraint ([ADR-004](../adr/ADR-004-l1-final-delivery-acceptance.md)): an L1 standalone Task awaits owner acceptance after required checks and internal review; a WorkflowRun likewise awaits owner acceptance of its final delivery. Internal tasks use the plan's review rules without individual owner acceptance. Pending delivery acceptance is explicit and precedes final completion of the delivery-bearing entity. Exact state names and change-request transitions remain contract work.
Candidate states CREATED, QUEUED, ASSIGNED, RUNNING, REVIEWING, COMPLETED, ARCHIVED; WAITING_DEPENDENCY, WAITING_RESOURCE, WAITING_APPROVAL, PAUSED, BLOCKED, FAILED, CANCELLED. Transition matrix unresolved.
