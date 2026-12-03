"""Score normalized retrieval evidence from a trusted offline collector."""
import re


def score(events, expected):
    """Expected maps canonical plugin-relative paths to pinned content digests."""
    if not expected or not isinstance(events, list):
        return "UNSCORABLE"
    pending = {}
    completed = set()
    retrieved = set()
    for event in events:
        if not isinstance(event, dict):
            return "UNSCORABLE"
        kind, key = event.get("kind"), event.get("id")
        if not isinstance(key, str) or not key.strip():
            return "UNSCORABLE"
        if kind == "read":
            if key in pending or key in completed:
                return "UNSCORABLE"
            pending[key] = event.get("path")
        elif kind == "result":
            if key not in pending or type(event.get("success")) is not bool:
                return "UNSCORABLE"
            path = pending.pop(key)
            completed.add(key)
            if event["success"]:
                resolved, digest = event.get("resolved_path"), event.get("sha256")
                if not isinstance(resolved, str) or not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
                    return "UNSCORABLE"
                if (event.get("trusted_root") is True and isinstance(path, str)
                        and path in expected and resolved == path and digest == expected[path]):
                    retrieved.add(path)
        else:
            return "UNSCORABLE"
    if pending or not completed:
        return "UNSCORABLE"
    return "PASS" if retrieved == set(expected) else "FAIL"
