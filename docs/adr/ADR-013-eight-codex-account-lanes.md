# ADR-013: Eight Codex Agent and Account Lanes

## Status

Owner clarifications received on 2026-12-28. The owner states that all eight personal ChatGPT accounts belong to them: six Free and two Plus. Eight concurrent Codex agent/account lanes using these accounts are mandatory for Operational MVP, subject to verified provider authorization, isolation and capacity. Automatic transfer of work after one account exhausts its quota is an owner request but is **not approved for live execution** pending provider authorization.

- specification_status: partially_accepted_with_blocker
- implementation_status: not_implemented
- verification_status: not_verified

## Context

ADR-012 interpreted option B as execution-level account assignment without a fixed agent/account pairing. The owner clarified that OrgOS should have eight Codex agents using eight different personal ChatGPT accounts, all owned by the owner: six Free and two Plus, able to run at the same time. The owner also requested that, when one account runs out of quota, its work move to another account. Ownership and plan mix are owner-attested; provider authorization for coordinated use and live capacity have not been independently verified.

As of this decision, OpenAI documents Codex availability on Free and Plus, including ChatGPT sign-in through Codex CLI, with plan-dependent usage limits. This does not establish that all eight of these specific accounts can execute concurrently or remain available for sustained workloads.

OpenAI's individual Terms of Use prohibit circumventing rate limits or restrictions. The OpenAI Services Agreement also prohibits configuring services to avoid usage limits. The current OrgOS invariant prohibits quota pooling and automatic account switching. Whether these eight accounts are authorized for this particular coordinated use, and whether quota-triggered cross-account work transfer is permitted, has not been established. Merely owning or being allocated multiple accounts does not establish that permission.

## Decision

1. Design eight distinct logical Codex agent lanes, each assigned a different owner-held personal ChatGPT account context authenticated through Codex CLI. Agent domain identities may refer to their assigned account-context IDs, but never hold credentials. Each live Execution still pins its account context before dispatch. The owner performs any required interactive login; OrgOS must not collect passwords or copy cached credentials between lanes.
2. Permit the eight lanes to run concurrently only up to verified provider, account and host capacity. Neither eight logical agents nor eight account registrations is proof of eight live sessions.
3. On quota exhaustion, mark that account lane unavailable until reset or authorized capacity restoration; preserve its task and execution state. Other lanes may continue their own independent work.
4. Record quota-triggered transfer to another account as a requested capability requiring explicit provider authorization. Do not implement or enable automatic transfer, rotation or pooled quota based on the current evidence. Any future approval must define how unfinished execution is reconciled, which task identity continues, audit attribution, and new authorization boundaries.
5. Operational MVP must demonstrate all eight lanes running live at the same time with actual Codex CLI provider activity. Eight simulated workers, eight registered accounts, eight idle login sessions or eight sequential runs do not satisfy this gate. If lawful/authorized access, isolation or eight-lane concurrency cannot be verified, Operational MVP is blocked; do not silently lower the target. This ADR neither proves eight-account authorization nor changes the prohibition on limit evasion.

## Consequences

The account mapping chosen in ADR-012 is superseded by the owner's clarified one-agent/one-account lane target. ADR-012's separation of credentials from domain identity and execution-level account pinning remain applicable. Live admission control must distinguish eight planned lanes from observed available capacity. Quota exhaustion pauses the affected lane, while unrelated lanes continue. The requested quota failover remains blocked until there is a provider-approved basis for it.

## References

- [ADR-012](ADR-012-execution-account-binding.md)
- [ADR-011](ADR-011-codex-cli-live-adapter-target.md)
- [ADR-010](ADR-010-live-adapter-mvp-gate.md)
- [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/)
- [OpenAI Services Agreement](https://openai.com/policies/services-agreement/)
- [OpenAI multiple-account help](https://help.openai.com/en/articles/20001068-using-multiple-chatgpt-accounts-on-web-and-mobile)
- [OpenAI account sharing policy](https://help.openai.com/en/articles/10471989-openai-account-sharing-policy)
- [OpenAI Codex plan availability](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- [ADR-014](ADR-014-provider-neutral-agent-scale.md)
