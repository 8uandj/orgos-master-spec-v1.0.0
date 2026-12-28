# ADR-012: Bind Codex CLI Accounts to Executions

## Status

Accepted by the Human Owner on 2026-12-28 through selection of option B. Its account-mapping interpretation was superseded by the owner's later clarification in ADR-013. Credential separation and execution-level pinning remain applicable. Account authorization, credential isolation and live behavior still require verification.

- specification_status: partially_superseded_by_ADR-013
- implementation_status: not_implemented
- verification_status: not_verified

## Context

ADR-011 selects Codex CLI as the initial live-adapter target. The owner wants Codex agents to use individual account logins. Two mappings were considered: one account attached permanently to every agent identity, or one authorized account context pinned to each live execution while agent identities remain credential-free. The owner selected the latter.

Codex CLI authentication is cached independently of OrgOS agent identity. A CLI configuration profile or a distinct `CODEX_HOME` directory alone does not establish process, filesystem or credential isolation. The number of accounts, their authorization and actual concurrent capacity remain unverified.

## Decision

1. Agent identity is a domain identity and holds no account credentials. The live provider boundary owns account context and credential access.
2. Each live Codex CLI Execution is pinned to exactly one authorized account context before dispatch. Its manifest, lease and audit record refer to a non-secret account-context identifier. Its process uses only that context; raw credentials never enter agent prompts, artifacts, logs or memory.
3. Continuation or resume of that Execution retains its account binding. A provider limit preserves work state and moves the affected work to an explicit wait or blocked state. OrgOS must not automatically switch accounts for a continuation or retry to evade a limit, pool account capacity or rotate credentials.
4. Account contexts may serve successive executions when authorized and available. The scheduler must derive live capacity from verified account and provider limits; the eight logical workers do not imply eight live account sessions.
5. Live use requires proof of authorization and OS-level credential/process isolation under MC-007 and MC-013. Account registration, login flow, concurrency policy and credential backend remain contract work. This ADR does not authorize use of any particular account or mark the adapter ready for the Operational MVP.

## Consequences

Dynamic agent creation does not require creating an account for each agent. A task can wait without occupying a worker while its bound execution is blocked on a provider limit. Provider scheduling and audit must track the account context separately from agent, worker, profile, session and lease. The implementation must prevent accidental credential reuse across isolated workers.

## Alternatives Considered

- **Permanent one-account-per-agent mapping:** rejected by the owner; it couples domain identity and credential lifecycle and makes dynamic agents depend on account creation.
- **Execution-bound account context:** selected; each live execution uses one authorized account context without exposing its credentials to the agent.

## References

- [ADR-011](ADR-011-codex-cli-live-adapter-target.md)
- [ADR-010](ADR-010-live-adapter-mvp-gate.md)
- [Provider interface](../contracts/provider-interface.md)
- [Architecture invariants](../architecture/invariants.md)
