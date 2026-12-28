# ADR-001: First-class Tasks and Workflow Runs

## Status

Accepted by the Human Owner on 2026-12-28.

Specification status: accepted for the decision below. Implementation status: not implemented. Verification status: not verified.

## Context

OrgOS supports independent tasks and dependency-based multi-agent workflows. Task retries, workflow progress and provider execution must be observable without conflating the work requested with a particular execution. Existing DMD-001 already distinguishes task, attempt, execution and review but does not define the relationship to workflow runs.

## Decision

- Task and WorkflowRun are first-class entities, each with its own ID, state and history.
- A Task records requested work, outputs and acceptance criteria. Its identity survives retries.
- A WorkflowRun represents one execution of a plan containing tasks and their dependencies. Its aggregate progress is distinct from individual task progress.
- A standalone Task can execute without creating a single-node WorkflowRun.
- A TaskAttempt records a particular attempt to fulfill a Task. Retrying records a new attempt against the same Task.
- An Execution records concrete provider execution activity. It remains distinct from TaskAttempt, WorkflowRun and provider session.
- Required review and artifact acceptance continue to govern completion. An uncertain external effect must be reconciled before automatic retry.

The owner approved the proposed model in the conversation with: “tôi chốt với cái bạn đề xuất”. Project work requires a project and milestones are conditional, as previously decided. Whether every standalone task must belong to a project remains an owner clarification; this ADR does not resolve that question. Cardinalities, transition matrices, membership/reuse of tasks across runs and execution-to-attempt cardinality remain contract design work.

## Consequences

Follow-up: [ADR-002](ADR-002-standalone-task-project-scope.md) resolves the project-association question recorded above: standalone Tasks may exist outside projects.

- Task history remains coherent through failure and retry; workflow progress can be monitored separately.
- Simple work does not require an artificial workflow wrapper.
- The domain needs explicit aggregation and consistency rules across these entities, including cancellation and recovery behavior.
- This decision constrains MC-002, MC-003, MC-005, MC-008 and MC-010. It does not approve those contracts or unblock application bootstrap.

## Alternatives Considered

1. **Task as the only primary entity:** fewer concepts, but whole-workflow cancellation, history and result aggregation become implicit.
2. **WorkflowRun as the mandatory root:** a uniform execution path, but independent tasks require single-node wrappers.

The accepted model preserves explicit task and workflow histories while supporting direct task execution.

## References

- [Decision register](decisions.yaml)
- [Domain model](../specifications/DMD-001.md)
- [Runtime](../specifications/ARP-001.md)
- [Architecture invariants](../architecture/invariants.md)
- [Contract gaps](../reviews/missing-contracts.yaml)
- Owner approval in the project conversation, 2026-12-28, following the Task/WorkflowRun model proposal.
