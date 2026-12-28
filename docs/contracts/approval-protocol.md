# approval-protocol
Status: proposed / incomplete.

Accepted plan-adaptation authority ([ADR-008](../adr/ADR-008-bounded-plan-adaptation.md)): initial approval includes permitted adjustment categories. Each Lead-proposed change requires deterministic validation against those boundaries, a new plan version and recorded authorization basis, preserving the original approval/version. Objectives, outputs, acceptance/review requirements and permission/budget limits remain unchanged. Unprovable eligibility requires owner approval; running work affected by input/requirement changes must be stopped/reconciled first. Exact version and authorization-lineage schemas remain contract work.

Accepted preplanning authority ([ADR-007](../adr/ADR-007-bounded-preplanning-discovery.md)): policy grants source-read and knowledge-search permissions plus a bounded discovery budget before work-plan approval. The owner request determines scope within that grant. Planning uses authorized, budgeted provider calls. Network/external tools and data egress require existing permission; read permission alone does not authorize disclosure. Discovery does not permit repository-code execution, dependency installation or source-data mutation. Draft plans and audit records may be persisted. Exhausted budget or needed permissions require an owner decision before expansion.

Accepted revision authority ([ADR-005](../adr/ADR-005-targeted-delivery-revision.md)): an owner change request on a pending delivery authorizes corrections within existing scope and limits. Expanded functionality, scope, budget or permissions require renewed approval under ADR-003. Required sensitive-action approvals still apply. Every revised delivery requires fresh owner acceptance after required checks/reviews; exact version binding remains contract work.
Bind action and parameters; expiry, replay prevention and policy revision semantics require contract review.

## Accepted L1 approval granularity

[ADR-003](../adr/ADR-003-l1-plan-approval.md) establishes owner approval of a plan and execution limits before work executes. The approval view includes objective, tasks, outputs, permissions, budget/resource limits and review conditions. In-scope tasks may proceed subject to policy; standalone tasks use a concise work description with the same boundaries. Sensitive actions require applicable separate approval. Scope expansion, budget increases and additional permissions require renewed approval. Authorized retries remain bounded; uncertain external effects stop automatic retry pending reconciliation and applicable human review.

This accepted granularity does not complete MC-004. Immutable revision binding, change detection, expiry, revocation, replay prevention and concurrency behavior still need a reviewed protocol and examples.

Final acceptance authority is resolved by [ADR-004](../adr/ADR-004-l1-final-delivery-acceptance.md): at L1 the owner accepts the final WorkflowRun or standalone Task delivery after required checks and reviews. The delivery includes artifacts, verification evidence and limitations. The owner can accept or request changes with feedback. Plan approval and final-delivery acceptance are distinct decisions; exact version binding and concurrency semantics remain contract work.
