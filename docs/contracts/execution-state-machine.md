# execution-state-machine
Status: proposed / incomplete.

[ADR-006](../adr/ADR-006-workflow-branch-failure.md): stopping a workflow scope prevents new dispatch there; running work follows safe cancellation and provider capabilities. Immediate termination and lease reclamation cannot be assumed. Reconcile permission, safety or uncertain-effect incidents before resolving the stop; exact procedures remain contract work.

[ADR-005](../adr/ADR-005-targeted-delivery-revision.md): revised tasks receive new attempts; changed artifacts receive new versions. Recheck downstream results affected by revisions. Revision rounds and resources stay within approved limits, and uncertain external effects remain subject to reconciliation. Exact attempt/review transitions remain contract work.
Separate attempt/execution/review lifecycle. Recovery and terminal retry semantics unresolved.

[ADR-004](../adr/ADR-004-l1-final-delivery-acceptance.md): waiting for final owner acceptance must not hold a logical worker solely for that wait. Reconcile execution/process state before safe lease release. Internal execution completion and final delivery acceptance are separate outcomes; exact transitions remain contract work.
