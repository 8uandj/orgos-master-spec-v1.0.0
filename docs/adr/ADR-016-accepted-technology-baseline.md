# ADR-016: Record the Owner-Accepted Technology Baseline

## Status

Accepted by the Human Owner in §12 of the [Master Project Handoff](../reconciliation/sources/owner-handoff-2026-12-28.md). Recorded here on 2026-12-28 to reconcile the older decision register, which still labeled a combined stack proposal as proposed.

- specification_status: accepted
- implementation_status: not_implemented
- verification_status: not_verified

## Context

The owner handoff explicitly names an accepted technology baseline. The decision register separately carried a proposed `stack` entry mixing some of those accepted choices with Tailwind and uv/pnpm, which the handoff does not approve. This status mismatch must be resolved without treating the whole combined proposal as accepted.

## Decision

1. Record these as owner-accepted technology choices: Linux, modular monolith, modular monorepo, Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, SQLite WAL, SQLite FTS5, React, Vite, REST, Server-Sent Events, transactional outbox, Typer, Rich, Textual, systemd user service, XDG Base Directory conventions and mock-first runtime.
2. Keep Tailwind, uv/pnpm, CI platform and TUI delivery timing as proposals or open implementation choices. Acceptance of Textual as the TUI technology does not imply the TUI is required in the initial MVP.
3. Keep exact versions beyond the stated major baselines, physical schema, sandbox and credential backend, live provider details, API payloads, license and benchmark thresholds subject to their respective contracts and decisions.

## Consequences

The accepted stack can guide contract design and later bootstrap without an additional owner choice about the named technologies. Its implementation and verification statuses remain open. The mixed proposed stack entry must not be used as evidence that unlisted tools were approved.

## References

- [Master Project Handoff §12](../reconciliation/sources/owner-handoff-2026-12-28.md)
- [Decision register](decisions.yaml)
- [ADR-015](ADR-015-reconstructed-baseline.md)
