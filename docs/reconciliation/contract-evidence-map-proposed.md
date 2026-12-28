# Proposed Contract Evidence Map

**Status:** Evidence method accepted in [ADR-009](../adr/ADR-009-prebootstrap-contract-evidence.md); group-specific evidence packages remain proposed until each MC contract is completed and owner-approved.
**Purpose:** Separate evidence needed to define and approve each contract before application bootstrap from implementation verification that can only happen later.
**Constraint:** All 17 contract groups remain required and owner-approved before BOOT-001 can be unblocked. This document does not waive, defer, or redefine an acceptance criterion.

## Evidence classes

- **Design package:** source/ADR links, version, owner, semantics, invariants, authority rules, failure behavior, examples, and explicit owner review.
- **Standalone harness:** a small contract-conformance runner or fixture set that does not import or bootstrap `src/orgos`; it exercises deterministic contract behavior using mocks or simulated state.
- **Isolated feasibility evidence:** a separate, scoped OS-level feasibility exercise with no live provider credentials. It must record its environment, permissions, observations, and limits.
- **Post-bootstrap verification:** implementation evidence against the already approved contract. It is not a substitute for pre-bootstrap approval and must not be claimed early.

## Group-by-group proposal

| Group | Pre-bootstrap approval package | Candidate pre-bootstrap verification | Later implementation verification |
|---|---|---|---|
| MC-001 Source reconciliation | Owner-reviewed source-to-requirement map, disposition, provenance, and unresolved items under Reconstructed Baseline | Static completeness/reference checks | Keep reconciliation current as approved changes are made |
| MC-002 Task lifecycle | State definitions, transition/guard matrix, terminal and retry rules, cancellation/pause/resume semantics | Standalone transition-table conformance fixtures, including invalid and concurrent-version cases | Persistence and API transition tests |
| MC-003 Attempt/execution/review | Entity relations, lifecycle matrices, result acceptance, retry, interruption, crash and unknown-side-effect rules | Standalone scenario harness with simulated provider/process outcomes and crash checkpoints | Durable recovery and provider-boundary integration tests |
| MC-004 Approvals/permissions | Scope/precedence model, request and decision states, immutable action binding, expiry/revocation, replay and audit rules | Positive/negative authorization fixtures, including stale policy and replay cases | Enforcement tests across API, CLI, tools and persistence |
| MC-005 Lease/scheduler/recovery | Lease/fencing lifecycle, capacity accounting, ownership, fairness, restart and reconciliation failure rules | Deterministic scheduler simulation for races, expiry, duplicate allocation and crash cases | Database transaction and daemon restart tests |
| MC-006 API/CLI/SSE | Endpoint/command inventory, schemas, errors, auth boundary, idempotency, pagination, versioning and event semantics | Static schema and example validation; review reconnect/replay examples | API/CLI parity and SSE ordering/reconnect tests |
| MC-007 Provider adapter | Capability and lifecycle contract, event/error taxonomy, idempotency, cancellation/resume and authorization boundary | Standalone mock-provider conformance harness; no credentials or live adapter | Mock adapter integration; live-provider work remains separately authorized |
| MC-008 Task/plan/workflow/artifact | Versioned schemas, DAG constraints, cross-record rules, role assignment, artifact provenance, review and failure semantics | Static schema validation plus standalone valid/invalid DAG and artifact fixtures | Runtime plan validation and artifact persistence tests |
| MC-009 Event/outbox | Event catalog, transaction ownership, ordering, dedupe, retry, dead-letter, replay and schema evolution | Standalone delivery model covering duplicate, reorder, crash and replay cases | SQLite transactional outbox and consumer integration tests |
| MC-010 Domain schema/migrations | Owner-reviewed relations, ownership, constraints, deletion/retention, backup, migration and rollback policy | Static schema review and migration/restore scenarios; no production schema implementation | Migration, backup/restore and rollback tests |
| MC-011 Department manifests/roles | Manifest/role schema, permission scope, lead modes, dynamic role lifecycle, compatibility and import errors | Apply standalone schema validation to all five current manifests and invalid fixtures | Import/version compatibility tests |
| MC-012 Memory/knowledge | Lifecycle, provenance, uncertainty, promotion authority, conflicts, retention, deletion/export and ACL/index rules | Standalone lifecycle and authorization-before-ranking fixtures | Index invalidation, retrieval, promotion and deletion integration tests |
| MC-013 Workspace/tool isolation | Owner-reviewed isolation boundary, shared-workspace opt-in, capabilities, paths/network/process and secret rules | Separate isolated Linux feasibility exercise in a temporary workspace; no live provider or application bootstrap | Threat-specific enforcement and regression tests before any live execution |
| MC-014 Department workflows | Versioned inputs/outputs, node types, roles, artifacts, policy, review, failure behavior and outcome criteria | Standalone mock workflow-runner harness with deterministic fixtures and explicit “mock evidence” labeling | Reproducible end-to-end mock runs through OrgOS runtime |
| MC-015 Traceability/backlog | Requirement → spec → contract → task → verification mapping, with documented orphan disposition | Static reference/link checks and task-specific acceptance review | Keep implementation and verification links synchronized as work lands |
| MC-016 UX/localization/accessibility | Owner-approved MVP flows, intervention/error states, localization and bounded observability/accessibility criteria | Reviewable wireframes/flow examples and static content/accessibility checklist | UI behavior and accessibility checks against implemented flows |
| MC-017 Benchmarks/release gates | Phase mapping, workload, hardware, sample size, metrics, aggregation and evidence threshold | Dry-run protocol using generated fixtures; no performance claim | Record measured release evidence against the approved protocol |

## Circularity addressed by the accepted evidence method

MC-007 asks for mock-provider tests, MC-014 asks for reproducible mock-run evidence, and MC-013 asks for isolation evidence. If any of these are interpreted as requiring the OrgOS application runtime, the current pre-bootstrap approval gate is circular.

ADR-009 accepts standalone harnesses for mock-provider and workflow conformance, plus a separately scoped Linux isolation feasibility exercise. The harnesses must not be represented as verification of the future OrgOS runtime. Runtime implementation evidence remains a distinct verification status after bootstrap. If a particular acceptance criterion cannot be met by this method, the contract remains open until the conflict is explicitly resolved.

## Group-specific acceptance still outstanding

Each MC group still needs its actual contract, required evidence and owner approval. MC-013 requires the scoped Linux feasibility evidence described in ADR-009. MC-010 requires an owner-reviewed logical and physical model plus a migration/restore contract before schema implementation; production migration code is later implementation work. No MC approval or bootstrap approval is inferred from ADR-009.
