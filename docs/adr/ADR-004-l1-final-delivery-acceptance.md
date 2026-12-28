# ADR-004: Owner Acceptance of Final Deliveries at L1

## Status

Accepted by the Human Owner through “tôi chọn A với các vận hành cụ thể bạn dề xuất”, following the L1 final-delivery alternatives in the project conversation.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

ADR-003 establishes plan approval before L1 execution. Adaptive internal review is already accepted. Final delivery acceptance needs a clear authority distinct from permission to execute the plan.

## Decision

1. At L1, the owner accepts the final delivery of a WorkflowRun or a standalone Task. Internal tasks undergo the checks and reviews specified by the approved plan without requiring owner acceptance of every internal task.
2. Required checks and internal reviews finish before submission to the owner. Agent self-report alone does not establish completion.
3. The delivery view presents artifacts, verification evidence and remaining limitations.
4. The owner can accept the delivery or request changes with feedback.
5. Pending owner acceptance is explicitly visible. Submission is not final completion of the delivery-bearing WorkflowRun or standalone Task.
6. Waiting for owner acceptance does not retain a logical worker solely for the wait. Lease release still follows process reconciliation and safe-release rules.

## Consequences

The owner reviews final deliveries rather than each internal task. Completion may wait on owner availability, but waiting deliveries do not consume worker capacity merely by existing. Final acceptance does not authorize unrelated sensitive actions such as publishing or deployment; ADR-003 and applicable policies continue to govern those actions.

Follow-up [ADR-005](ADR-005-targeted-delivery-revision.md) establishes targeted revision after an owner change request. Exact state names, acceptance-to-artifact-version binding and concurrent acceptance/cancellation semantics remain contract work. This resolves final acceptance authority left open by ADR-003. MC-002, MC-003, MC-004, MC-005, MC-008, MC-014 and MC-016 remain incomplete; BOOT-001 remains blocked.

## Alternatives Considered

- **Owner accepts final delivery (selected):** supervised quality control with a possible owner review queue.
- **Automatic completion after approved checks/reviews:** reduces owner interaction but was not selected as the initial L1 default.

## References

- [ADR-003](ADR-003-l1-plan-approval.md)
- [Task lifecycle](../contracts/task-state-machine.md)
- [Attempt/execution/review lifecycle](../contracts/execution-state-machine.md)
- [Architecture invariants](../architecture/invariants.md)
- TSK-009 in [requirements](../../backlog/requirements.yaml).
