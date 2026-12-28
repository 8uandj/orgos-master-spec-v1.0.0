# ADR-014: Provider-Neutral Agent Capacity Beyond the Initial Eight

## Status

Accepted product direction by the Human Owner on 2026-12-28. Codex CLI remains the first live adapter and eight concurrent Codex lanes remain the Operational MVP gate. Additional providers and larger capacity are later expansion targets, not implemented or verified.

- specification_status: accepted_direction
- implementation_status: not_implemented
- verification_status: not_verified

## Context

The owner specified an initial pool of eight personal ChatGPT accounts for eight concurrent Codex agents: six Free and two Plus. Once the system is stable, the owner wants more than eight agents and agents backed by other providers, naming Claude and Gemini as examples. The initial count and provider must not become permanent domain or schema limits.

## Decision

1. Keep Agent, Task, WorkflowRun, TaskAttempt, Execution, scheduling, approval, audit and artifacts provider-neutral. Codex-specific authentication, sessions, limits and invocation belong behind the Codex CLI adapter.
2. Treat eight as the mandatory **initial Codex live-capacity release gate**, not a maximum agent count. Define agent identities, provider adapters, account contexts and scheduling capacity as extensible collections; avoid fixed eight-slot enums, tables and interfaces.
3. A future provider adapter must declare capabilities and limitations, including authentication model, concurrent capacity, streaming, interruption, resume, tool execution and usage reporting. The control plane must validate requested behavior against those capabilities and policy before dispatch.
4. Claude and Gemini are candidate future adapters only. Their specific interfaces, authorization, terms, capability parity and delivery order require separate decisions and verification. Do not infer that their account model or quotas match Codex CLI.
5. Capacity expansion or cross-provider routing must preserve provider-specific authorization, credential isolation, task provenance and approved budgets. This direction does not authorize quota pooling or switching accounts to evade limits.

## Consequences

The architecture can add agents and providers without changing core domain identities. The Operational MVP remains focused on eight verified concurrent Codex lanes. Future provider integrations need their own contract evidence and release criteria. Capacity shown in the UI must distinguish configured agents, available accounts, scheduler slots and observed live sessions.

## References

- [ADR-013](ADR-013-eight-codex-account-lanes.md)
- [ADR-010](ADR-010-live-adapter-mvp-gate.md)
- [Provider interface](../contracts/provider-interface.md)
- [Runtime specification](../specifications/ARP-001.md)
