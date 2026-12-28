# ADR-011: Codex CLI as the Initial Live Adapter Target

## Status

Accepted target by the Human Owner on 2026-12-28 through “codex cli”. The later account-mapping clarification is in ADR-013; authorization and integration feasibility remain unresolved.

- specification_status: accepted_for_target_only
- implementation_status: not_implemented
- verification_status: not_verified

## Context

ADR-010 requires an authorized, isolated live adapter for the Operational MVP. The owner selected Codex CLI and requested that Codex agents log in by individual account. ADR-013 later clarified the target as eight distinct agent/account lanes; authorization and concurrent capacity remain unverified.

The installed CLI is `codex-cli 0.179.0` and exposes `codex login`, `codex login status` and `codex exec`. Official OpenAI documentation states that Codex CLI can sign in with ChatGPT or an API key, `codex exec` reuses stored CLI authentication, and cached credentials may be stored under `CODEX_HOME` or in an OS credential store. Its `--profile` option layers configuration; it is not an account isolation mechanism.

## Decision

1. Prioritize Codex CLI for the first live adapter feasibility and contract design work.
2. Keep agent identity, logical worker, provider profile, authentication account, provider session and execution lease separate. An agent's login must not be represented as its domain identity.
3. Treat per-account isolation as a requirement to investigate. ADR-013 defines the eight-lane target, while ADR-012 retains execution-level account pinning. Do not perform logins or assume that multiple ChatGPT accounts may be coordinated programmatically until authorization and feasibility have been verified.
4. A live Codex CLI execution must be attributable to one authorized account context. No automatic account rotation, quota pooling or profile switching to evade limits is permitted. On a limit, preserve state and wait or block as the provider contract defines.
5. The live adapter remains gated by MC-007 provider behavior, MC-013 isolation and ADR-010 release evidence. Mock-first development and pre-bootstrap contract approval continue to apply.

## Consequences

The first live feasibility effort has a concrete CLI target. Account storage and process isolation require explicit design, especially because the CLI can cache credentials. ADR-013 defines the later eight-agent/eight-account lane target without placing credentials in agent identities.

## Alternatives Considered

- **Codex CLI (selected target):** uses the owner's preferred Codex workflow; authorization and account isolation still require proof.
- **Codex App Server:** remains a later candidate, not the first target selected here.
- **Generic API or local model:** remain extensibility options, not the first target selected here.

## References

- [ADR-010](ADR-010-live-adapter-mvp-gate.md)
- [ADR-012](ADR-012-execution-account-binding.md)
- [ADR-013](ADR-013-eight-codex-account-lanes.md)
- [Provider interface](../contracts/provider-interface.md)
- [Architecture invariants](../architecture/invariants.md)
- [Official OpenAI authentication documentation](https://learn.chatgpt.com/docs/auth)
- [Official OpenAI non-interactive mode documentation](https://learn.chatgpt.com/docs/non-interactive-mode)
- [Official OpenAI CLI command documentation](https://learn.chatgpt.com/docs/developer-commands)
