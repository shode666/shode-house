# Cook routing evidence receipt

## Purpose and boundary

Only when the user explicitly requests a routing evidence receipt, summarize the
evidence already available for the current `/cook` turn. Do not emit this receipt
during normal work. No extra tool call, file reread, artifact, or workflow step is
allowed merely to populate it.

This is a reporting contract, not a host tracer. It does not make an event
observable, authenticate a hook, or prove that model prose is true.

## Evidence levels

- **Observed** — a host event or tool transcript in the current run directly
  identifies the entry invocation, workflow file open, or reference file open.
  Name that event or tool record as the source.
- **Self-reported** — the router states what it selected, but the current host
  evidence does not independently show that action. Self-reported is never
  upgraded to observed because the final answer repeats it.
- **Unknown** — neither direct host/tool evidence nor a trustworthy router record
  establishes the field. Missing evidence is unknown, not false and not zero.

Inventory and installation records show discoverability only. They do not prove
that an entry was invoked, a workflow was selected, or a reference was read.

## Receipt

Keep the receipt concise and attach a level and source to every field:

```text
Routing evidence
- entry: <cook | other | unknown> — <observed | self-reported | unknown> — <source>
- workflow: <consult | init | spec | implement | review | resume | unknown> — <level> — <source>
- references: <paths actually opened | none observed | unknown> — <level> — <source>
```

For `references`, observed means the current host/tool trace names the file that
was opened. A link in `cook`, a preloaded catalog, a generated package inventory,
or a claim in model output is not an observed read. If a host exposes no suitable
event, use self-reported when the router record is available; otherwise use
unknown and state the host limitation.

Do not add token, cache, or latency claims unless the host exposes those exact
measurements for this run. Do not claim cross-host comparability from unlike
fields.
