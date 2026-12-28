# Traceability

## Approved decision links

ADR-015 replaces mandatory verbatim source recovery with an owner-reviewed Reconstructed Baseline for MC-001. Historical audit reports remain unchanged. The baseline mapping and all 17 MC approvals are still outstanding before BOOT-001.

ADR-014 keeps agent count and provider implementations extensible after MVP; Claude and Gemini are future adapter candidates, not MVP requirements. ADR-013 supersedes ADR-012's account-mapping interpretation with eight distinct Codex agent/personal-ChatGPT-account lanes using Codex CLI sign-in (six Free, two Plus). Actual eight-lane concurrent live execution is mandatory for Operational MVP, subject to verified authorization, isolation and capacity. ADR-012's credential separation and execution pinning still apply. MC-005, MC-007, MC-013 and MC-017 must preserve the distinction between agent identity, account context, session, lease and observed live capacity. Quota-triggered cross-account work transfer was withdrawn and is out of scope; account authorization, isolation and capacity remain unverified.

ADR-011 selects Codex CLI for the initial live-adapter feasibility work. It does not mark live integration implemented or verified.

ADR-010, as amended by ADR-013, adds a mandatory live Codex CLI eight-lane concurrency gate for the Operational MVP. MC-007, MC-013, MC-014 and MC-017 must define its detailed evidence; this decision does not mark live integration implemented or verified.

ADR-009 approves the independent evidence method for MC-001 through MC-017. It does not mark any MC contract accepted; implementation and verification links remain open until the corresponding work and evidence exist.

| Existing requirement | Decision | Contract dependencies | Implementation / verification |
|---|---|---|---|
| Source authority and known requirement inventory | ADR-015: Reconstructed Baseline with provenance, uncertainty and owner review; original eight verbatim drafts are not required | MC-001, MC-015 | Not accepted / not verified |
| RES-003, RES-004, RES-006 | ADR-014: provider-neutral core, capability-aware adapters and agent capacity beyond the initial eight; Claude/Gemini are later candidates | MC-005, MC-007, MC-010, MC-013, MC-017 | Not implemented / not verified |
| RES-006, RES-007 | ADR-010 and ADR-013: eight concurrent, authorized live Codex lanes with overlapping actual provider activity are mandatory for Operational MVP | MC-005, MC-007, MC-013, MC-014, MC-017 | Not implemented / not verified |
| RES-004, RES-005, RES-008, RES-009 | ADR-012 and ADR-013: eight distinct agent/account lanes, credential-free agent identities and execution-level account pinning; quota exhaustion pauses only the affected lane with no cross-account failover | MC-005, MC-007, MC-013, MC-017 | Not implemented / not verified |
| TEAM-004, TEAM-006, TSK-012 | ADR-008: authorized bounded plan/team adaptation, deterministic validation and preserved plan versions | MC-002, MC-003, MC-004, MC-005, MC-008, MC-011 | Not implemented / not verified |
| ORG-004, TLS-002, RES-003, MEM-004 | ADR-007: bounded preplanning discovery, authorized provider use and separate egress permission | MC-004, MC-005, MC-007, MC-012, MC-013, MC-016 | Not implemented / not verified |
| TSK-002, TSK-007, TSK-008 | ADR-006: independent branch continuation, failed-dependency blocking and scoped safe stopping | MC-002, MC-003, MC-004, MC-005, MC-007, MC-008, MC-014, MC-016 | Not implemented / not verified |
| TSK-002, TSK-007, TSK-009 | ADR-005: targeted bounded revision, affected dependency rechecks, preserved history and renewed final acceptance | MC-002, MC-003, MC-004, MC-008, MC-014 | Not implemented / not verified |
| TSK-009 review/acceptance | ADR-004: owner accepts final L1 delivery after internal checks/reviews; explicit pending state without worker retention solely for waiting | MC-002, MC-003, MC-004, MC-005, MC-008, MC-014, MC-016 | Not implemented / not verified |
| ORG-004 autonomy | ADR-003: L1 plan approval and bounded execution, with separate sensitive-action approval | MC-002, MC-004, MC-005, MC-006, MC-008, MC-016 | Not implemented / not verified |
| TSK-007 bounded retry | ADR-003: automatic retry only within approved bounds; reconcile uncertain effects | MC-003, MC-004, MC-005 | Not implemented / not verified |
| PRJ-002 standalone task | ADR-001: direct Task execution without a WorkflowRun | MC-002, MC-003, MC-008, MC-010 | Not implemented / not verified |
| PRJ-002 standalone task | ADR-002: optional project association; organization and applicable department policy | MC-004, MC-006, MC-008, MC-010, MC-012, MC-016 | Not implemented / not verified |
| TSK-002 DAG | ADR-001: WorkflowRun has independent identity and aggregate progress | MC-002, MC-003, MC-005, MC-008, MC-010 | Not implemented / not verified |
| TSK-007 bounded retry | ADR-001: new TaskAttempt preserves Task identity | MC-002, MC-003, MC-005 | Not implemented / not verified |
| TSK-009 review/acceptance | ADR-001 preserves separate review and artifact acceptance gates | MC-003, MC-008 | Not implemented / not verified |

These links refine existing requirement IDs without approving their complete contracts. Existing BOOT-001, CORE-001 and POC-001 remain blocked; their generic acceptance criteria and full dependency graph still require refinement before execution.

backlog/requirements.yaml preserves known PRD identifiers and priorities. Implementation and test links are intentionally null until source reconciliation and task refinement. Missing requirements from original documents must be restored. No claim of complete traceability.
