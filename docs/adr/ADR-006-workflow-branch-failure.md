# ADR-006: Independent Branch Continuation After Task Failure

## Status

Accepted by the Human Owner through “tôi đồng ý với nguyên tắc A này”, in response to the independent-branch continuation proposal and its rules.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

A task can fail after exhausting authorized retries while other workflow branches still have valid inputs. The workflow needs a default failure policy that preserves useful work and respects dependency, resource and safety boundaries.

## Decision

1. By default, block work dependent on the failed result and allow independent branches to continue only when their inputs remain valid and execution stays within approved limits.
2. Display the failure and affected blocked tasks. A WorkflowRun cannot complete while required outputs remain missing.
3. Permission failures, indications of unsafe execution or uncertain external effects stop the potentially affected scope for reconciliation. If that scope cannot be established, stop the whole WorkflowRun for reconciliation.
4. An approved plan may instead select whole-workflow stop behavior for tightly coupled branches or high continuation costs.
5. Stopping first prevents new dispatch in the affected scope. Running tasks follow safe cancellation and provider capability rules; immediate termination is not assumed.

## Consequences

Local failures need not stop unrelated productive work. Continued work may nevertheless need revision later, so plans can select a more conservative failure policy. Dependency and input validity must be enforced deterministically; apparent graph independence alone does not establish independence from a shared unsafe resource or uncertain external effect.

Exact error classification, scope determination, aggregate state transitions, reconciliation outcomes and provider cancellation procedures remain contract work. This decision does not waive required outputs, authorize extra retries or expand approved limits.

## Alternatives Considered

- **Independent branch continuation (default):** uses available capacity while containing failures, but requires explicit dependency and impact handling.
- **Stop the whole workflow (plan-selectable):** limits potentially wasted work, but local failures interrupt all branches.

## References

- [ADR-003](ADR-003-l1-plan-approval.md)
- [ADR-005](ADR-005-targeted-delivery-revision.md)
- [Task lifecycle](../contracts/task-state-machine.md)
- [Execution lifecycle](../contracts/execution-state-machine.md)
- [Invariants](../architecture/invariants.md)
- MC-002, MC-003, MC-004, MC-005, MC-007, MC-008, MC-014 and MC-016 remain incomplete. BOOT-001 remains blocked.
