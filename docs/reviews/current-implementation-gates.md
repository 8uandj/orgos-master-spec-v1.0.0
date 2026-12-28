# Current Implementation Gates

**Recorded:** 2026-12-28  
**Scope:** Current decision status after ADR-001 through ADR-016; earlier audit reports remain historical evidence.

## What can start now

No further product preference is required to begin the pre-bootstrap specification and contract work. The owner has authorized a Reconstructed Baseline (ADR-015), so the eight unavailable verbatim original drafts are not required. Contract definitions, deterministic mock harnesses, task refinement, traceability and isolated Linux feasibility work may proceed under ADR-009. This work is preparation, not OrgOS application bootstrap.

## Gates before application bootstrap

1. Complete MC-001 through MC-017 with the evidence and explicit owner approval required by each group. The current contract notes and proposed evidence map do not count as approvals.
2. Review and complete the [MC-001 Reconstructed Baseline draft](../reconciliation/MC-001-baseline-review-draft.md): source and decision references, requirement disposition, limitations, assumptions and unresolved items. Preserve the prior audit reports without treating their full-source-recovery language as the current gate.
3. Resolve or explicitly disposition critical specification conflicts and produce task-specific acceptance and requirement-to-task-to-verification links. Repair the BOOT-001 dependency and acceptance contract before unblocking it.
4. Keep mock-first and isolated Linux feasibility evidence separate from application-runtime verification. Do not start live provider execution solely on account ownership or product intent.

## Gates before Operational MVP

The Codex CLI adapter must pass authorized, isolated end-to-end execution with eight distinct owner-held personal ChatGPT account lanes (six Free, two Plus) performing actual overlapping live work. The owner will perform required interactive account logins at the live-feasibility stage; credentials are not needed for pre-bootstrap work. Actual capacity and provider authorization for coordinated use remain unverified. A lane that exhausts quota pauses; automatic cross-account transfer is out of scope. More agents and Claude/Gemini adapters are later expansion candidates under ADR-014.

## Owner input timing

- **Now:** No additional product decision or credential is required for pre-bootstrap contract work.
- **As each MC package becomes reviewable:** Explicit approval or correction from the owner is required by the accepted 17-contract gate.
- **Before live feasibility:** Owner participation in sign-in and evidence that the intended eight-account use is authorized; no passwords or cached credentials should be provided in chat or repository files.

This note does not mark any contract complete, BOOT-001 ready, or live access authorized.
