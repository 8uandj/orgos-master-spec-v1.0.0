# ADR-007: Bounded Discovery Before Plan Approval

## Status

Accepted by the Human Owner through “tôi đồng ý với phương án A và các giới hạn”, following the preplanning discovery proposal in the project conversation.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

An agent needs sufficient context to propose a useful plan. ADR-003 requires approval before executing the planned work and leaves the authorization boundary for preparing that plan open. Requiring approval for each ordinary read would introduce repeated interruptions.

## Decision

1. Policy defines permitted discovery sources and a discovery budget in advance. The owner's request defines the work scope within that authority.
2. Before plan approval, the agent may read files and metadata and search knowledge within existing permissions.
3. Provider calls used for planning must use an authorized backend and count toward the discovery budget. Mock-first and separate live-provider authorization remain applicable.
4. Discovery does not authorize executing repository code, installing dependencies or modifying source data.
5. Network access and external tools require existing policy permission. Permission to read internal material does not imply permission to send it outside the organization, including to an external model provider.
6. The application may persist draft plans and audit records.
7. When the discovery budget is exhausted or additional permission is needed, request an owner decision before expanding discovery.

## Consequences

Agents can gather context without repeated read approvals while the application enforces discovery limits outside model prompts. A read-only source operation still needs access and data-egress checks. Planning calls consume capacity and budget despite preceding work-plan approval.

Exact budget units/defaults, allowed-source representation, tool capability mapping, accounting and enforcement mechanisms remain contract work. This decision resolves the general preplanning boundary in ADR-003; MC-004, MC-005, MC-007, MC-012, MC-013 and MC-016 remain incomplete. BOOT-001 remains blocked.

## Alternatives Considered

- **Bounded discovery under existing policy (selected):** fewer interruptions and better-informed plans, requiring enforceable permissions and budget accounting.
- **Owner approval for each discovery batch:** close supervision at the cost of extra interaction before a usable plan exists.

## References

- [ADR-003](ADR-003-l1-plan-approval.md)
- [Approval protocol](../contracts/approval-protocol.md)
- [Threat model](../security/threat-model.md)
- [Architecture invariants](../architecture/invariants.md)
