# ADR-002: Optional Project Association for Standalone Tasks

## Status

Accepted by the Human Owner on 2026-12-28 through the response “tôi chọn A” to the standalone-task project-association alternatives.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

Project work requires a project and milestones are optional according to scale. ADR-001 allows a Task to execute without a WorkflowRun. Whether standalone tasks also require a project was left open.

## Decision

A standalone Task may exist and execute outside a project. Organization policy and applicable department policy govern it. It may later be associated with a project. Project association and WorkflowRun membership are separate concepts.

This resolves the project-association question in ADR-001. Detailed rules for authorization, policy re-evaluation, data access, history and association during active execution remain contract work. Association must respect existing invariants: it cannot automatically broaden permissions, disclose artifacts or make a stale approval valid.

## Consequences

Small requests can be created without selecting a project or creating an artificial Inbox project. Project association must be optional in the domain and interfaces. MC-004, MC-008, MC-010 and MC-012 must define how later association affects permissions and linked data; MC-006 and MC-016 must expose direct task creation. These contracts are not approved by this decision.

## Alternatives Considered

- **Optional project association (selected):** convenient direct tasks, with explicit scope-change rules needed later.
- **Mandatory project association with an Inbox project:** uniform project scope, but mixes unrelated work and adds an artificial container for simple requests.

## References

- [ADR-001](ADR-001-task-and-workflow-run.md)
- [Decision register](decisions.yaml)
- [Domain model](../specifications/DMD-001.md)
- [Invariants](../architecture/invariants.md)
- PRJ-002 in [requirements](../../backlog/requirements.yaml).
