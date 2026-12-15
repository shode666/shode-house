# Scope manifest

Claude Code installs ship the scope hooks and checker. The hooks judge a project
only once it has `.shode-house/state`, which the plugin never creates implicitly.
See the enforcement ceiling in [`references/scope-lock.md`](../scope-lock.md).
For Codex and Cursor, use scoped ownership and serialized writes under the harness;
do not claim script enforcement from this reference alone.

## Writing the manifest

The router translates the Scope Contract's `Files` field into `agents[].owns` and
records any plan-approved self-amendment boundary in `agents[].allowed_roots`. Save
the live manifest under `.shode-house/scope/<encoded-bd-id>.json`. Replace slashes
with `--` in the filename and keep the original ID in `bd_id`.

- [`manifest.schema.json`](manifest.schema.json) defines the version 1 authoring
  shape. The checker performs JSON syntax checks and some command-specific checks.
  Schema validation is a separate authoring step.
- [`example.manifest.json`](example.manifest.json) shows a claimed path, an unclaimed
  path within an approved boundary (`references/scope-lock.md`), an adapter-recorded
  binding, and shared-file strategies. The `ci.yml` / `golden.json` example uses
  `coupled_with` so both files are checked for drift, based on commit `ac632a3`.

An agent can write paths claimed by its `owns` patterns, subject to shared-file
strategies. An unclaimed path inside its `allowed_roots` returns
`NEEDS_AMENDMENT` (4). The eligible `--amend` operation adds the exact path to
`owns` and preserves the boundary. An unclaimed path outside the boundary
returns `DENY` (1). The main-session check considers `owns`, `allowed_roots`,
and shared-file keys of active scopes.

## Bindings and earlier manifests

The current binding map is keyed by harness instance ID. Each entry records
`platform`, `role`, and `label`. Its label must already exist in `agents[].agent`.
The adapter records the binding with `--bind-record`. The agent-facing `--bind`
invocation itself reports status, and the hook observes that invocation to record
the binding. See [the Scope Contract protocol](../scope-lock.md) for the bind command
on Claude Code. The same instance and label can bind again idempotently. Another
instance cannot bind that label, and the bound instance cannot switch labels.

Earlier manifests that omit `allowed_roots` retain explicit ownership and have
no self-amendment boundary. An omitted or empty `bindings` map represents a
manifest before binding. The older flat map (instance ID to label string) is
invalid under the current schema. Binding commands reject that flat shape with
exit 64. Ownership commands still read the owned paths. Recover binding by asking
the router for a fresh Scope Contract and recording fresh adapter bindings.

## Running the checker

```bash
scripts/scope-check.sh <bd-id> <agent> <path>
scripts/scope-check.sh <bd-id> <agent> <path> --amend
scripts/scope-check.sh <bd-id> <agent> <path> --snapshot
scripts/scope-check.sh <bd-id> <agent> <path> --verify
scripts/scope-check.sh <bd-id> <path> --main-check
```

The direct checker uses `.shode-house/` as its engagement marker and returns
0 with no output when that directory is absent. When engaged, the command determines
the verdict. See the usage and exit code table in `scripts/scope-check.sh`.
