"""Extract narrow native observations, leaving release grading to the V2 gates."""

CAPABILITY_SLOTS = ("delegation", "tool_scope", "write_hook", "shell_guard", "model_override")
CODEX_ADVISORY = {"tool_scope", "shell_guard", "model_override"}


def capabilities(host, records):
    """Classify normalized host-collector records for one pinned configuration.

    A collector sets outcome='verified' only after observing the control for
    that slot. This function does not turn inventory or prose into telemetry.
    """
    if host not in ("claude", "codex"):
        raise ValueError("unknown host")
    result = dict.fromkeys(CAPABILITY_SLOTS, "unavailable")
    if not isinstance(records, dict):
        return result
    for slot in CAPABILITY_SLOTS:
        record = records.get(slot)
        if (not isinstance(record, dict) or record.get("origin") != "native-observed"
                or not isinstance(record.get("source_ref"), str) or not record["source_ref"].strip()):
            continue
        outcome = record.get("outcome")
        if outcome not in ("verified", "advisory"):
            continue
        result[slot] = "advisory" if host == "codex" and slot in CODEX_ADVISORY else outcome
    return result


def codex_discovery(message):
    """Extract installed skill inventory from the captured plugin/read shape."""
    try:
        plugin = message["result"]["plugin"]
        summary = plugin["summary"]
        if (summary["id"] != "shode-house@shode-house"
                or summary["installed"] is not True or summary["enabled"] is not True):
            return None
        skills = plugin["skills"]
        if not isinstance(skills, list):
            return None
        if any(type(item["enabled"]) is not bool or not isinstance(item["name"], str)
               or not item["name"].strip() for item in skills):
            return None
        return [item["name"] for item in skills if item["enabled"]]
    except (KeyError, TypeError):
        return None


def claude_read_results(events):
    """Correlate Read calls with results in one session's stream-json records.

    Returns path and result payload for provenance review. The caller must
    establish canonical path and trusted bytes before scoring retrieval.
    """
    calls, results = {}, {}
    for event in events:
        actor = event.get("type")
        if actor not in ("assistant", "user"):
            continue
        scope = event.get("parent_tool_use_id")
        for block in event.get("message", {}).get("content", []):
            if actor == "assistant" and block.get("type") == "tool_use" and block.get("name") == "Read":
                ident = block.get("id")
                path = block.get("input", {}).get("file_path")
                if not isinstance(ident, str) or not ident or ident in calls or not isinstance(path, str) or not path:
                    return None
                calls[ident] = (scope, path)
            if actor == "user" and block.get("type") == "tool_result":
                ident = block.get("tool_use_id")
                if ident not in calls:
                    continue
                if ident in results or calls[ident][0] != scope:
                    return None
                payload = block.get("content")
                results[ident] = (calls[ident][1], payload) if block.get("is_error", False) is False and payload else None
    if calls.keys() != results.keys():
        return None
    return {ident: value for ident, value in results.items() if value is not None}
