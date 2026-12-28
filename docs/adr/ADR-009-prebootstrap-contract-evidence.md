# ADR-009: Independent Contract Evidence Before Application Bootstrap

## Status

Accepted by the Human Owner on 2026-12-28 through “tôi đồng ý”, following the independent verification proposal in the project conversation.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

The owner requires all 17 MC contract groups to be complete and approved before BOOT-001. MC-007 requires mock-provider exercise, MC-014 requires reproducible mock workflow runs, and MC-013 calls for isolated Linux feasibility evidence before live execution. Those evidence needs must be addressed without relying on an OrgOS application runtime that the current gate has not yet authorized.

## Decision

1. Produce contract definitions and their required evidence before application bootstrap. Use standalone deterministic harnesses and fixtures where a behavior needs exercise. Harnesses must not import or bootstrap `src/orgos` or silently become product runtime.
2. Exercise MC-007 with a standalone Mock Provider contract harness and MC-014 with reproducible Engineering and Research mock workflow fixtures. Label mock research as simulated; it is not evidence of real-world source collection or research quality.
3. Produce a separately scoped, isolated Linux feasibility exercise for MC-013 in a temporary workspace, without live-provider credentials. Record environment, permissions, observations and limitations. Any actual OS-level experiment must comply with applicable authorization and isolation rules.
4. Use schemas, examples, transition matrices, failure scenarios, reference checks and owner review for the other groups as required by each group's acceptance criteria. MC-010 still requires an owner-reviewed logical and physical model and migration/restore contract before schema implementation; production migration artifacts belong to later implementation verification.
5. Preserve separate specification, implementation and verification statuses. Pre-bootstrap contract evidence establishes only what it directly exercises. Test the OrgOS implementation against the approved contracts after bootstrap.
6. Do not silently relax any acceptance criterion. If a standalone method fails to satisfy a specific criterion, record the conflict and seek an explicit owner decision before that contract is accepted.
7. All 17 contract groups still require completion and explicit owner approval before BOOT-001. Approval of this evidence method is not approval of any individual contract or of bootstrap.

## Consequences

The contract gate can be evaluated with concrete pre-bootstrap evidence while preserving the later implementation-verification gate. This adds standalone harness and fixture maintenance work. Evidence must identify its test subject and limits so a simulated pass is not mistaken for runtime reliability or live-provider authorization.

## Alternatives Considered

- **Independent pre-bootstrap evidence (selected):** preserves the existing owner-approved gate and gives reviewable behavior evidence.
- **Bootstrap before completing all contracts:** would require a separate owner decision changing the accepted gate and was not selected.

## References

- [Contract evidence map](../reconciliation/contract-evidence-map-proposed.md)
- [MC audit](../reviews/missing-contracts.yaml)
- [Architecture invariants](../architecture/invariants.md)
- [Implementation roadmap](../specifications/IMP-001.md)
