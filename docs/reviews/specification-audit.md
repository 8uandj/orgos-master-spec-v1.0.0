# OrgOS specification consolidation audit

**Task:** CON-001  
**Package:** OrgOS Master Specification v1.0.0  
**Review status:** Audit complete; owner review required  
**Decision status:** No proposed decision promoted; no conflict silently resolved

## Executive summary

This package is a useful inventory and reconstruction candidate, but it is not implementation-ready. The eight specifications consistently defer to the accepted decisions in several important areas: Linux target, hybrid daemon/on-demand runtime, REST + SSE, modular monorepo, L1 autonomy default, FTS5-first retrieval, mock-first provider work, and prohibition on quota pooling or automatic account switching. The architecture invariants give a strong safety baseline.

The package itself states that the original DMD, ARP, DAS, MKA and UXS drafts are unavailable and that PRD/SAD are summarized. Therefore completeness and source fidelity cannot be certified. The included documents contain logical descriptions and candidate interfaces, while lifecycle matrices, payloads, authorization semantics, provider signatures, physical schema, and concrete security boundaries remain incomplete. The requirement registry has no implementation or test links, and the task backlog does not yet provide task-specific acceptance criteria.

**Readiness recommendation:** keep BOOT-001 and downstream runtime work blocked until source reconciliation and owner approval of the relevant contracts. CON-001 can be considered a review deliverable, but its “no unresolved critical conflict” criterion cannot be claimed satisfied while source fidelity and contract decisions remain open.

## Evidence labels

- **Verified:** directly present in the files reviewed or produced by the package validation command.
- **Assumption:** a reading used to organize this audit; it is not an accepted product decision.
- **Unresolved:** requires source recovery, a human decision, or a reviewed contract.
- **Missing source:** an original or authoritative document not present in this package.

## Scope and evidence

Reviewed required inputs: `AGENTS.md`, `README.md`, `docs/index.md`, `docs/source-gaps.md`, `docs/adr/decisions.yaml`, `docs/architecture/invariants.md`, and `backlog/tasks/CON-001.yaml`.

Also reviewed all eight `docs/specifications/*-001.md` files, every department manifest and charter, both reference workflow YAML files, all ten JSON schema candidates, the contract README and five contract notes, requirements and milestone registries, all task files, traceability, testing strategy, security threat model, installation candidate, glossary, and the validator.

**Verified source limitation:** `docs/source-gaps.md` says the verbatim DMD, ARP, DAS, MKA and UXS drafts are unavailable and PRD/SAD are summarized. It also says exact schema, protocol enums, API payloads, department role templates and UX command contracts are candidates only. No missing requirement was reconstructed in this audit.

## Accepted-decision consistency

| Area | Audit result | Evidence / remaining issue |
|---|---|---|
| Platform and runtime | Consistent at summary level | PRD/SAD target Linux and hybrid daemon/on-demand runtime. Installation describes foreground/systemd-user candidates; deployment details remain candidates. |
| Interfaces and transport | Consistent | Accepted CLI and Web, REST + SSE are reflected. Exact routes, payloads, command grammar, event names and versioning are unresolved. TUI is an accepted target in decisions but its implementation timing is only proposed. |
| Repository / architecture | Consistent at logical level | Modular-monolith boundary aligns with accepted modular monorepo. Exact module ownership and import rules are not specified. |
| Autonomy and authorization | Consistent in principle | L1 default and policy enforcement appear in decisions/invariants. Department/project override precedence and complete policy vocabulary are not specified. |
| Retrieval | Consistent | FTS5 and metadata first; semantic/graph later. Authorization-before-relevance is stated. Index lifecycle, deletion, reindex and ACL-change behavior are absent. |
| Provider and limits | Consistent | Mock first; live requires verified authorization/isolation; no automatic profile switching or quota pooling. Eight logical workers are explicitly not eight authorized sessions. Provider feasibility/concurrency is unresolved. |
| Identity and workspace | Consistent in principle | Persistent/ephemeral identities, department/organization scope, and isolated-default/shared-supported workspace appear. Identity lifecycle, membership changes and workspace boundary contracts are incomplete. |
| Organization / leadership | Partially specified | Hybrid hierarchy, flat default and persistent/acting leads are accepted. Manifests only declare `structure: flat`; there is no hierarchy or lead-mode contract. Flat manifests fit the default but do not demonstrate all accepted modes. |
| Memory and learning | Consistent in principle | Personal updates and proposed skills are present; shared knowledge validation and untrusted retrieval are explicit. Promotion/rejection lifecycle and validation authority are unspecified. |
| Release / roadmap | Unresolved mapping | Accepted release sequence is Alpha → Operational MVP → Beta → Advanced; IMP-001 uses phases 0–8 and labels phase 6 MVP validation, phase 7 Beta/dogfooding. The mapping and gate semantics are not explicit, so no direct contradiction is asserted. |

## Findings by specification

### PRD-001 — Product requirements

- **Verified:** states scope, lifecycle hierarchy, standalone tasks, MVP surface, NFRs and candidate benchmarks; it appropriately disclaims guarantees beyond measured tests.
- **Gap:** requirements are summarized rather than source-complete; many concepts in accepted decisions (identity/workspace variants, academy, research modes, project configuration) are not linked to requirement IDs.
- **Gap:** benchmark definitions lack workload, sample, environment, measurement method and pass/fail procedure. They remain proposed, not acceptance criteria.

### SAD-001 — System architecture

- **Verified:** responsibilities and invariant-bearing components are named; outbox, idempotency, provider sandboxing and localhost authentication are acknowledged.
- **Gap:** module boundaries, persistence ownership, transaction boundaries, error propagation, process model and interfaces between orchestrator/scheduler/supervisor/tool gateway/recovery are not contracted.
- **Unresolved:** SQLite WAL, XDG layout, systemd-user service and credential backend are proposed baselines, not accepted decisions.

### DMD-001 — Domain and database

- **Verified:** identifies a broad logical entity catalog and separates identity/role/worker/profile and task/attempt/execution/review.
- **Gap:** relationships, ownership, cardinalities, uniqueness, deletion/retention, version pinning and lifecycle semantics are absent. Physical schema is explicitly deferred.
- **Contract implication:** migration work must not be inferred from the logical catalog alone.

### ARP-001 — Runtime and communication

- **Verified:** DAG validation, immutable execution manifest, message envelope concepts, capability-aware resume and no automatic profile switching are present.
- **Gap:** provider port signatures and message schemas are pending. No contract defines capability discovery, start/event ordering, cancellation, approval, resume, health, close, idempotency or error mapping.
- **Unresolved:** lead release/checkpoint/resume behavior needs a process/resource lifecycle contract.

### DAS-001 — Departments

- **Verified:** five departments and two intended reference workflows are identified; dynamic roles and declarative manifests are intended.
- **Gap:** role templates, skills, scope/permissions, lead behavior, workflow inputs/outputs, review rules and department-specific acceptance criteria are not defined. “Manifest-ready” is not a validation contract.
- **Inconsistency of evidence:** all manifests say `proposed_template`; the two reference workflows say `proposed`, although ADR decisions describe five manifests and Engineering/Research operational references. This is a status/acceptance gap, not evidence that the accepted decision changed.

### MKA-001 — Memory and knowledge

- **Verified:** scope, types, access-first retrieval, FTS5-first ordering, lifecycle verbs, provenance and secret prohibition are represented.
- **Gap:** no state machine defines candidate, validated, promoted, superseded, rejected, expired or archived knowledge; authority, evidence threshold and conflict resolution are unspecified.
- **Gap:** retention, export/deletion, ACL changes, provenance fields and uncertainty representation lack measurable acceptance criteria.

### UXS-001 — UX/UI and CLI

- **Verified:** command-center/conversation model, observability goals, CLI/Web parity, read-only DAG/YAML-first progression and later replay are named.
- **Gap:** command grammar, output and exit-code contract, API operations, authorization/error UX, accessibility/localization, event subscription/reconnect semantics and operational acceptance flows are absent.
- **Unresolved:** “full observability” and “adaptive” targets need bounded MVP definitions.

### IMP-001 — Implementation roadmap

- **Verified:** vertical slice order, security baseline, mock-first constraints, release gates and uncalibrated effort are stated.
- **Gap:** roadmap phases do not link to requirement IDs, tasks, test IDs, deliverables, owners or measurable exit criteria. POC-001 depends on BOOT-001 although feasibility is also a phase-0 concern; dependency/order intent is unclear.
- **Gap:** “authorized live adapter” in a release gate needs an explicit owner authorization and a separate live-test boundary; it must not be interpreted as authorization to integrate credentials now.

## Department manifests and workflow candidates

All five manifests are minimal and marked `proposed_template`. They give IDs, version, autonomy, structure, roles, dynamic-role flag and reference-workflow flag. They do not encode role permissions, skills, lead/acting-lead mode, policy scope, input/output schemas, version compatibility, provenance, or validation rules. Department charters defer to DAS-001 and explicitly make role examples non-binding.

The Engineering and Research workflows are simple DAG candidates with plan → approval → domain work → review/report sequence. They lack node types, task contracts, owners/roles, artifact contracts, failure/skip/cancel behavior, policy binding, review criteria and measurable workflow acceptance. The files are not proof that the reference workflows are operational.

## Contract candidates

The ten JSON schemas describe minimal structural proposals and make no claim to be accepted runtime contracts. Several use unconstrained `{}` array items; schemas permit unknown properties by default; identifiers and versions are plain strings; domain constraints and cross-record rules are not expressible here. `contracts/README.md` itself says DAG, authorization, lifecycle and cross-record constraints need application validation.

The five `docs/contracts` notes are status markers rather than complete contracts. In particular, task states are listed without a transition matrix, while execution and review lifecycle separation is asserted without states or transition guards. The gap list is in `missing-contracts.yaml`.

## Traceability and acceptance audit

- **Verified:** `backlog/requirements.yaml` preserves a broad reconstructed requirement registry, but every entry has `implementation: null` and `test: null`.
- **Verified:** `docs/roadmap/traceability.md` explicitly disclaims complete traceability and says original requirements must be restored.
- **Verified:** BOOT-001, CORE-001 and POC-001 each repeat the same three generic acceptance criteria. These do not define task-specific outputs or measurable pass conditions.
- **Verified:** CON-001’s own acceptance criteria require owner-approved relevant contracts, actual verification evidence and no unresolved critical conflict. The first and third require owner review/decisions beyond this report; source reconciliation is impossible from absent originals.
- **Finding:** no auditable requirement → implementation task → test mapping exists. A complete traceability matrix is blocked by missing source requirements and absent tests/runtime.

## Validation performed

Command: `python3 scripts/validate_package.py`  
Actual result: `PASS: 8 specifications, 5 manifests, JSON schema structure. Not semantic or runtime validation.`

The command verifies the presence of eight named spec files, five named department manifests, and that each JSON schema’s required keys exist in its properties. It does not validate YAML, semantic consistency, contract behavior, source completeness, runtime, provider behavior or security. `VALIDATION.txt` separately records YAML parse success and absence of runtime/provider/security/integration tests; those statements were not independently re-run by the command above.

## Prioritized consolidation actions

1. **P0 — Recover authoritative sources.** Obtain original PRD/SAD and full DMD/ARP/DAS/MKA/UXS drafts; reconcile section by section and record omitted/changed requirements. Do not invent replacements.
2. **P0 — Owner adjudication.** Resolve entries in `specification-conflicts.yaml`, starting with source authority and the acceptance status of manifests/workflows. Keep proposed stack/provider/security choices proposed until approved.
3. **P0 — Approve execution and authorization contracts.** Define task, attempt, execution, review, approval, permission, lease/recovery and external-effect semantics before runtime/bootstrap work that depends on them.
4. **P0 — Approve API/provider/event contracts.** Define REST/SSE/CLI contracts and provider capability, lifecycle, error and cancellation behavior, including explicit boundaries for live authorization.
5. **P1 — Complete domain/department/workflow contracts.** Specify entity relations, role and manifest validation, workflow node/artifact contracts, knowledge promotion, memory lifecycle and workspace isolation.
6. **P1 — Repair traceability and backlog acceptance.** Restore requirement IDs from sources, map each requirement to implementation tasks and verification IDs, and replace generic acceptance criteria with task-specific observable outcomes.
7. **P1 — Define feasibility and release evidence.** Clarify POC/BOOT ordering, benchmark procedures, release phase mapping, test environments and evidence required for each gate.

## Owner decision boundary

This report is a review artifact, not approval of contracts or changes to accepted decisions. Human Owner approval is still required for relevant contracts and for any decision that would resolve a conflict or promote a proposal. Runtime implementation and live provider integration remain outside this task.
