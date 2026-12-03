"""Aggregate normalized telemetry for externally established disjoint scopes."""


def count(value):
    return type(value) is int and value >= 0


def usage(host, records, expected_scopes):
    """Return inclusive input, cache read and output totals, or None for unknown.

    The trusted collector must exclude overlapping summaries and establish the
    complete scope roster independently of whichever counters were present.
    """
    if host not in ("claude", "codex") or not expected_scopes or not isinstance(records, list):
        return None
    scopes = set()
    input_total = cache_total = output_total = 0
    for row in records:
        if not isinstance(row, dict):
            return None
        scope = row.get("scope")
        if not isinstance(scope, str) or scope not in expected_scopes or scope in scopes:
            return None
        raw_input, cached, output = (row.get(key) for key in ("input", "cache_read", "output"))
        if not all(map(count, (raw_input, cached, output))):
            return None
        if host == "claude":
            creation = row.get("cache_creation")
            if not count(creation):
                return None
            raw_input += creation + cached
        elif cached > raw_input:
            return None
        scopes.add(scope)
        input_total += raw_input
        cache_total += cached
        output_total += output
    if scopes != expected_scopes:
        return None
    return input_total, cache_total, output_total


def latency(start_ms, terminal_ms, outcome):
    """Return terminal outcome and elapsed ms from the same collector clock."""
    if (not count(start_ms) or not count(terminal_ms) or terminal_ms < start_ms
            or outcome not in ("succeeded", "failed", "timeout")):
        return None
    return outcome, terminal_ms - start_ms
