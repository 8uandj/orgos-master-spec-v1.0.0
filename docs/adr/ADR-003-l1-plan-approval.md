# ADR-003: Plan Approval with Execution Limits at L1

## Status

Accepted by the Human Owner through “tôi đồng ý với B và các quy tắc đề xuất”, following the L1 approval alternatives in the project conversation.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

L1 Supervised is the initial default for all five departments. Approval granularity must allow useful multi-task execution while retaining owner control over scope, permissions and resources. Existing invariants require deterministic authorization, immutable approval binding and separate approval of sensitive actions.

## Decision

1. The L1 default is owner approval of a plan and its execution limits. Tasks within that approved scope may proceed without individual start approvals, subject to applicable policy and dependencies.
2. Before execution, the owner sees the objective, tasks, expected outputs, requested permissions, resource/budget limits and review conditions.
3. A standalone Task uses a concise work description with the same approval boundaries; no WorkflowRun wrapper is required.
4. Sensitive actions still require separate approval as specified by policy. Plan approval does not grant a blanket exception.
5. Scope expansion, increased budget or additional permissions require renewed owner approval before the expanded work executes.
6. Retries explicitly authorized by the plan may run within their approved bounds. Uncertain external effects require a stop and reconciliation; the existing human-review requirement remains applicable.

## Consequences

The owner reviews a bounded unit of work rather than every ordinary task start. The application must bind approval to an immutable plan/work-description revision and enforce its limits. Agents cannot interpret approval as permission to expand their authority. CLI and Web must display the same approval content and apply the same governance rules.

Planning itself needs an existing authorization boundary; this decision does not authorize unrestricted tools before plan approval. Exact limits, revision comparison, expiry/revocation, stale approvals, partial execution during changes and final result-acceptance authority remain contract work. MC-004 remains incomplete. This decision does not approve all contracts or unblock BOOT-001.

## Alternatives Considered

- **Approval before each task:** close supervision with frequent interruption and repetitive approvals.
- **Plan plus execution-limit approval (selected):** fewer interruptions and clear scope, requiring explicit enforcement of changes and limits.

## References

- Follow-up: [ADR-008](ADR-008-bounded-plan-adaptation.md) defines preapproved adjustment boundaries and versioned validation of Lead-proposed changes. Exact approval/revision binding remains contract work.

- Follow-up: [ADR-007](ADR-007-bounded-preplanning-discovery.md) establishes bounded discovery before plan approval; exact enforcement and budget contracts remain open.

- Follow-up: [ADR-004](ADR-004-l1-final-delivery-acceptance.md) resolves final result-acceptance authority recorded above: the owner accepts the final delivery at L1.

- [Decision register](decisions.yaml)
- [Approval protocol](../contracts/approval-protocol.md)
- [Runtime specification](../specifications/ARP-001.md)
- [UX specification](../specifications/UXS-001.md)
- [Architecture invariants](../architecture/invariants.md)
- [Contract gaps](../reviews/missing-contracts.yaml): MC-002, MC-003, MC-004, MC-005, MC-006, MC-008, MC-016.
