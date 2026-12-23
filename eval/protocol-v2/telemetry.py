"""Aggregate normalized telemetry for externally established disjoint scopes."""


def count(value):
    return type(value) is int and value >= 0


def usage(host, records, expected_scopes):
    """Return the historical (inclusive input, cache read, output) projection."""
    details = usage_breakdown(host, records, expected_scopes)
    if details is None:
        return None
    return tuple(details["totals"][key] for key in ("input", "cache_read", "output"))


def usage_breakdown(host, records, expected_scopes):
    """Preserve normalized counters by scope; None means incomplete or invalid.

    The collector must independently establish a complete, disjoint scope
    roster (including children and retries). Scope IDs alone cannot detect
    distinct records whose underlying requests overlap.
    """
    if host not in ("claude", "codex") or not expected_scopes or not isinstance(records, list):
        return None
    by_scope = {}
    for row in records:
        if not isinstance(row, dict):
            return None
        scope = row.get("scope")
        if not isinstance(scope, str) or scope not in expected_scopes or scope in by_scope:
            return None
        raw_input, cached, output = (row.get(key) for key in ("input", "cache_read", "output"))
        if not all(map(count, (raw_input, cached, output))):
            return None
        creation = None
        if host == "claude":
            creation = row.get("cache_creation")
            if not count(creation):
                return None
            uncached = raw_input
            inclusive = raw_input + creation + cached
        else:
            if cached > raw_input:
                return None
            inclusive = raw_input
            uncached = raw_input - cached
        reasoning = row.get("reasoning")
        if reasoning is not None and (not count(reasoning) or reasoning > output):
            return None
        by_scope[scope] = dict(
            input=inclusive, uncached_input=uncached, cache_read=cached,
            cache_creation=creation, output=output, reasoning=reasoning,
            total=inclusive + output,
        )
    if by_scope.keys() != expected_scopes:
        return None
    totals = {}
    for key in ("input", "uncached_input", "cache_read", "cache_creation", "output", "reasoning", "total"):
        values = [row[key] for row in by_scope.values()]
        totals[key] = None if None in values else sum(values)
    return {"totals": totals, "by_scope": by_scope}


def latency(start_ms, terminal_ms, outcome):
    """Return terminal outcome and elapsed ms from the same collector clock."""
    if (not count(start_ms) or not count(terminal_ms) or terminal_ms < start_ms
            or outcome not in ("succeeded", "failed", "timeout")):
        return None
    return outcome, terminal_ms - start_ms
