# MC-001 Reconstructed Baseline Review Draft

**Status:** Draft for owner review. MC-001 is not accepted.  
**Authority:** [ADR-015](../adr/ADR-015-reconstructed-baseline.md) permits reconstruction without the eight verbatim original drafts.  
**Primary available source:** [Owner handoff](sources/owner-handoff-2026-12-28.md), SHA-256 `93565beec00ea9e2b26e1b4256211ac7d0c986e1b778677671cef21cde94ac82`. This is a verbatim copy of the user-provided attachment, not a copy of the missing original specifications.

## Scope and disposition method

The [requirement source map](MC-001-requirement-source-map-draft.yaml) inventories all 85 IDs currently in `backlog/requirements.yaml`. It records each ID's current terse wording, candidate target specification, source reference, source strength and proposed disposition. A handoff section reference supports a concept only; it does not certify the exact historical wording or detailed behavior of an unavailable original specification. The map currently has 49 concepts explicitly present in the handoff, 26 partial or inferred matches, 5 concepts supported by the accepted tools decision, and 5 entries without an identified source. None is marked implemented, verified or owner-approved by this map.

Proposed dispositions:

- `retain_candidate`: concept is supported by the handoff or an accepted decision; detailed contract still required.
- `review_scope`: source supports a nearby idea but not the exact backlog wording or scope; owner review required before promotion.
- `park_outside_canonical_baseline_proposed`: no current source found; recommend retaining the backlog record as a historical candidate while excluding it from the canonical implementation scope until the owner supplies a use case or approves removal.

## Source-to-specification coverage

| Handoff section | Candidate destination | Current disposition / limitation |
|---|---|---|
| §4 Reconstructed Baseline | ADR-015, source-gaps, MC-001 | Accepted method; baseline mapping and owner acceptance pending |
| §5 Core Product Vision | PRD-001, DAS-001, ARP-001 | Broad capabilities represented; acceptance and boundaries incomplete |
| §6 Organization Structure | DAS-001, five department manifests | Five departments represented; full role/manifest contracts pending MC-011 |
| §7 Personal Technology Academy | DAS-001, MKA-001, UXS-001 | Long-term scope represented; distinct backlog coverage and competency evidence need review |
| §8 Dynamic Organization Model | DAS-001, DMD-001, ARP-001 | Core identity and team ideas represented; detailed lifecycle pending MC-003/MC-011 |
| §9 Organizational Work Model | PRD-001, DMD-001, ARP-001 | Later ADR-001/002/003/008 refine scope; DAG and artifact contract pending MC-008 |
| §10 Resource and Provider Model | ARP-001, SAD-001 | Later ADR-010–014 refine live target and scale; authorization/capacity unverified |
| §11 Runtime Architecture | ARP-001, SAD-001 | Recovery, lease and provider semantics pending MC-003/005/007 |
| §12 Accepted Technology Baseline | SAD-001, IMP-001, decision register | ADR-016 reconciles the accepted named technologies; Tailwind, uv/pnpm and TUI timing remain proposed |
| §13 Governance and Security | SAD-001, ARP-001, invariants | Exact approval and isolation contracts pending MC-004/013 |
| §14 Memory and Knowledge Architecture | MKA-001 | Types/scopes represented; lifecycle and access contract pending MC-012 |
| §15 User Experience | UXS-001 | Experience target represented; flows, CLI/API and localization pending MC-006/016 |
| §16 MVP Scope | PRD-001, IMP-001, reference workflows | Later ADR-010/013 add eight live Codex lanes; workflow contract pending MC-014 |
| §17 Development Strategy | IMP-001, ADR-009 | 17 pre-bootstrap approvals still required; benchmark/release evidence pending MC-017 |
| §18 Audit Findings | Existing audit reports, MC gap list | Historical findings preserved; full-source-recovery gate superseded by ADR-015 |

## Source-backed areas with incomplete requirement-ID coverage

These are reconciliation gaps, not automatically approved new requirements. Before MC-001 acceptance, decide whether each needs a new requirement ID, a clarified existing ID, or documented exclusion.

| Gap | Source | Candidate disposition |
|---|---|---|
| Academy assessment, curriculum, competency evidence and progress | Handoff §7 | Separate long-term requirements; complete Academy is outside initial MVP |
| Research fact/interpretation/hypothesis distinctions, evidence and counterevidence | Handoff §6 Department 5; §16 Research workflow | Clarify requirements and MC-014 artifact schema |
| Four autonomy levels, policy inheritance and sensitive-action approval | Handoff §13; ADR-003 | Clarify ORG-004 and MC-004 |
| Versioned artifacts and provenance | Handoff §5, §9, §14 | Clarify TSK-009 and MC-008/012 |
| Transactional outbox, idempotent consumers, event semantics | Handoff §12; SAD-001 | Add/clarify event requirements under MC-009 |
| CLI/Web parity, SSE, localization and accessibility | Handoff §11, §15 | Add/clarify interface and UX requirements under MC-006/016 |
| Backup/export/import and retention/deletion | Handoff §14, §17; PRD-001 | Add/clarify data lifecycle and operational requirements under MC-010/012 |
| Eight concurrent live Codex lanes for Operational MVP | ADR-010, ADR-013 | Add explicit release requirement and evidence under MC-017 |
| Provider-neutral capacity beyond eight and later Claude/Gemini adapters | ADR-014 | Add explicit post-MVP expansion requirement; no live adapter claim |

## Open decisions for MC-001 review

1. Recommend parking the five backlog items with no identified source outside the canonical implementation scope: `ORG-008` marketplace, `AGT-005` personality, `COM-006` broadcast, `COM-007` discussions and `TLS-011` SDK. Keep their backlog history. The owner may instead provide a use case and approve inclusion or remove a candidate.
2. Review the 26 partial matches in the requirement map for their exact scope and priority. Do not infer historical approval from the existing `status: reconstructed` label.
3. Review ADR-016's reconciliation of the handoff's accepted technology list against the older mixed `stack: proposed` entry. The conflict is recorded and resolved in the current register, but MC-001 review must confirm the source mapping.
4. Assign canonical requirement IDs and dispositions to the source-backed gaps above, then update requirement-to-contract-to-task traceability under MC-015.
5. Review the eight candidate specifications against this map and approve the Reconstructed Baseline only when source limitations and omissions are explicit. Approval of MC-001 does not approve MC-002 through MC-017.

## Historical evidence

The earlier [source inventory](source-inventory.yaml), [recovery report](recovery-report.md), [remediation integration report](../reviews/remediation-integration-report.md) and [implementation readiness audit](../reviews/implementation-readiness.md) are preserved unchanged. Their mandatory-verbatim-recovery language describes the earlier gate, which ADR-015 superseded.
