# ADR-010: Authorized Live Adapter Required for Operational MVP

## Status

Accepted by the Human Owner on 2026-12-28 through the request that the MVP include a live adapter and be usable immediately, following the release-gate alternatives in the project conversation. The owner later made eight concurrent Codex agent/account lanes mandatory for this gate (ADR-013).

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

The roadmap lists an authorized live adapter among release gates, but the product decision had not stated whether the Operational MVP depended on it. A Mock Provider can exercise orchestration and governance yet cannot demonstrate that OrgOS performs useful work with a real model. The owner intends to use the MVP in practice.

## Decision

1. Operational MVP requires a working live Codex CLI adapter with verified authorization and isolation. It must be integrated with the OrgOS execution path and support eight distinct Codex agents using eight distinct personal ChatGPT account contexts in actual concurrent execution, as required by ADR-013. This is a mandatory release gate, not an aspirational capacity target.
2. Development and contract verification remain mock-first. Authorization and feasibility of a particular provider are separate gates. This decision does not select a provider, authorize credentials, assume provider concurrency, or permit account rotation, quota pooling or limit evasion.
3. Release evidence must show eight overlapping live executions with actual provider activity, one per distinct authorized account context, and trace each execution to its agent lane, session, lease and artifact without exposing credentials. It must distinguish simulated logical-worker capacity from observed live-provider capacity and identify the authorized access path, tested capabilities, limits and failure behavior. MC-007, MC-013, MC-014 and MC-017 define the exact acceptance procedure.
4. If authorization, isolation or actual eight-lane concurrency cannot be established, the product may have an internal milestone but must not be declared the Operational MVP. Quota-triggered account failover is a separate blocked request and is not required to pass this gate.

## Consequences

The MVP represents usable real-provider operation with eight verified concurrent Codex lanes. Its release schedule depends on authorization of the eight personal accounts for this use, adapter feasibility, host capacity and a verified isolation boundary. Mock-only or fewer-than-eight-lane work remains valuable as an engineering milestone but cannot satisfy the live gate. Exact reference-workflow live scenarios and supporting acceptance procedures remain to be defined in MC-007, MC-013, MC-014 and MC-017.

## Alternatives Considered

- **Mock-only Operational MVP:** independent of live-provider access, but does not meet the owner's intended use.
- **Authorized live adapter required (selected):** aligns the release claim with practical use while adding an external feasibility and authorization dependency.

## References

- [Decision register](decisions.yaml)
- [Implementation roadmap](../specifications/IMP-001.md)
- [Product requirements](../specifications/PRD-001.md)
- [Specification conflicts](../reviews/specification-conflicts.yaml)
- [Architecture invariants](../architecture/invariants.md)
- [ADR-013](ADR-013-eight-codex-account-lanes.md)
