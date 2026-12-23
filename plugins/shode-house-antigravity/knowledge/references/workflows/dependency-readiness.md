# Dependency readiness

Check only dependencies needed for the authorized work, in the project-declared
workspace root and package-manager version/configuration.

| State | Action |
|---|---|
| READY | Required dependencies are available in this environment; do not reinstall. Reuse readiness only while workspace, manager/config, manifest, lockfile and installed state still match. |
| RESTORE | If a consistent existing manifest and lockfile pin the dependency graph, restore project-local dependencies in immutable/locked mode. The main session on Simple or eligible Main-led Bounded, or the existing authorized build worker, owns this step. No tier escalation solely for locked restore and no bootstrap worker. |
| MODIFY | Adding, removing or upgrading dependencies, creating or repairing a lockfile, or changing resolution is a separate scoped change. Route at least Bounded with the applicable authority and independent gates; never treat it as restore. |
| BLOCKED | Missing/inconsistent lockfile for a needed restore, denied lifecycle/network/write authority, unavailable tools or failed restore: stop dependent work and report the observed cause. No unlocked fallback or unchanged retries. |

Restore does not grant permission: preserve host/sandbox, scope, approval and
R0/R1/R2 checks. Preflight lifecycle policy before executing: a frozen lockfile
does not constrain script side effects. Use project-approved restore mode executing
zero lifecycle scripts when supported and sufficient. If scripts are necessary, require existing
explicit authority and host confinement for child writes and network. Otherwise
return BLOCKED or route to the authorized security gate; post-checks do not
replace pre-execution confinement. Do not install
globally or change registry/configuration. Check manifest and lockfile digests
before/after and check for out-of-scope writes; unexpected drift blocks progress.
Record workspace/root, manager/version, command/exit status, hashes and worker
identity with a raw evidence reference. Fetch alone is not a build/test; run the
required checks separately and preserve independent review and project evidence.
