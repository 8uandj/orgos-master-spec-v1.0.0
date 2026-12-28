# ADR-008: Plan Adaptation Within Approved Boundaries

## Status

Accepted by the Human Owner on 2026-12-28 through “tôi đồng ý với lựa chọn A cùng các giới hạn”, following the bounded plan-adaptation proposal.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

Dynamic teams and plans need to adapt during execution while preserving ADR-003's owner-approved scope, permissions and budget. Immutable approval binding must remain meaningful across plan revisions.

## Decision

1. Initial plan approval includes the permitted categories of adjustment, such as equivalent-capability agent substitution or task subdivision. These examples are not blanket permissions; the approved adjustment boundaries determine what is permitted for a given plan.
2. A Lead may propose changes within those boundaries. Application logic must validate them before application.
3. Adjustments preserve the objective, required outputs, acceptance criteria, review requirements and permission/budget limits.
4. Adding a specialist uses only already authorized permissions and data sources. It cannot automatically broaden access.
5. Each adjustment creates a new plan version, retaining the approved version and recording the change and its authorization basis. The original approval is not rewritten or represented as direct owner approval of the new version.
6. Deterministic validation checks the DAG, dependencies, permissions and limits. If the application cannot establish that the change falls within authorized boundaries, it requests owner approval before applying it.
7. Inputs and requirements of running tasks cannot be silently changed. Stop/reconcile affected running work before applying an impacting change.

## Consequences

Routine authorized adjustments avoid repeated owner interaction, while new plan versions preserve auditability. The application needs explicit permitted-change rules and cannot rely on an agent's claim that a change serves the same objective. Sensitive actions still require applicable separate approval. Scope, permission or budget expansion still requires renewed approval under ADR-003.

Exact change categories, revision schemas, authorization lineage, concurrent-update guards and safe application of changes remain contract work. This decision does not approve the entire plan/approval contracts or unblock BOOT-001.

## Alternatives Considered

- **Bounded adaptation (selected):** enables dynamic teams, requiring deterministic validation and versioned evidence.
- **Owner approval of every plan change:** simpler supervision, but repeated interruptions for routine authorized adjustments.

## References

- [ADR-003](ADR-003-l1-plan-approval.md)
- [ADR-005](ADR-005-targeted-delivery-revision.md)
- [ADR-006](ADR-006-workflow-branch-failure.md)
- [Architecture invariants](../architecture/invariants.md)
- MC-002, MC-003, MC-004, MC-005, MC-008 and MC-011 remain incomplete.
