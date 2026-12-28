# ADR-015: Reconstructed Baseline Replaces Verbatim Source Recovery

## Status

Accepted by the Human Owner in the OrgOS Master Project Handoff. Recorded here on 2026-12-28 to align the current decision register with that earlier explicit instruction.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

The eight original Master Specifications were developed in a long conversation and their complete verbatim texts are no longer practically recoverable. Earlier audit and remediation reports treated full source recovery as mandatory. The owner explicitly replaced that requirement with a Reconstructed Baseline process. Historical reports remain evidence of what was known when they were written; they are not the current source-recovery gate.

## Decision

1. Build the canonical Master Specification from available repository documents, accepted decisions, audit reports, requirements/backlog, the owner handoff, collaborative decisions and newly approved requirements. Do not represent reconstructed text as a verbatim original.
2. Record provenance, source limitations, inferred or proposed requirements, omissions and owner-approved changes. Resolve conflicts explicitly and obtain owner acceptance for the baseline and its contract groups.
3. Do not require the eight unavailable verbatim originals as a prerequisite to MC-001 or application bootstrap. If originals later become available, reconcile them as new evidence without silently replacing the accepted baseline.
4. Preserve historical audit reports unchanged. A current readiness assessment must cite this ADR when older reports still call for full source recovery.
5. This decision does not approve any of the 17 MC contract groups or unblock BOOT-001. All 17 still require their stated evidence and explicit owner approval before application bootstrap.

## Consequences

The owner does not need to locate the original eight documents before contract work can continue. MC-001 becomes a source-to-reconstructed-requirement mapping with explicit provenance and uncertainty. The baseline and all contracts still need review before runtime implementation.

## References

- [Source gaps](../source-gaps.md)
- [Contract evidence map](../reconciliation/contract-evidence-map-proposed.md)
- [ADR-009](ADR-009-prebootstrap-contract-evidence.md)
- [Historical remediation report](../reviews/remediation-integration-report.md)
