# Model record (security and domain gates, every host)

Per security or domain return: `model: required= requested= served= source=host/self result=`.
- Required: `opus` for security, the routed tier for domain. `model_policy: sonnet-only` sets `sonnet`, result `downgraded`.
  Codex: the model the user set for the session or agent; never pass a Claude alias.
- Match = requested and served in the required family or higher (haiku < sonnet < opus < fable); versions may differ.
- Mismatch = lower, unavailable, or a host reroute notice. `.shode-house/config.yaml` `model_downgrade`:
  `block` (default): no retry, `BLOCKED: model-downgraded`, ask the user.
  `accept` (say so once per session): one `sonnet` retry, `PASS (model_downgraded)`, never a plain PASS.
- `source=host` = worker transcript or host result. Only the worker's word, or no served model exposed (Codex):
  `served=unobservable` or `source=self`, `PASS (model unverified)`.
- Other roles: retry once on the next lower tier, record `model_downgraded`; never blocks.
