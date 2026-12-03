"""Offline gate for collector-verified native entry evidence."""
import argparse
import json
import re
from pathlib import Path

from workers import present

HOSTS = ("claude", "codex")
ENTRY = "shode-house:cook"


def score(record, host, revision):
    if (not isinstance(record, dict) or host not in HOSTS
            or not re.fullmatch("[0-9a-f]{40}", revision)):
        return "UNSCORABLE"
    # This marker is assigned by the collector, never by assistant prose.
    if record.get("origin") != "native-observed":
        return "UNSCORABLE"
    if not all(present(record.get(key)) for key in
               ("host", "host_version", "revision", "session_id", "inventory_ref", "invocation_ref")):
        return "UNSCORABLE"
    if record["host"] != host or record["revision"] != revision:
        return "FAIL"
    entries, invocation = record.get("public_entries"), record.get("invocation")
    if (record.get("inventory_complete") is not True or not isinstance(entries, list)
            or not all(map(present, entries)) or not isinstance(invocation, dict)
            or not all(present(invocation.get(key)) for key in ("session_id", "entry", "outcome"))):
        return "UNSCORABLE"
    if (entries != [ENTRY] or invocation["session_id"] != record["session_id"]
            or invocation["entry"] != ENTRY):
        return "FAIL"
    if invocation["outcome"] == "succeeded":
        return "PASS"
    return "FAIL" if invocation["outcome"] in ("failed", "blocked", "timeout") else "UNSCORABLE"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=HOSTS)
    parser.add_argument("revision")
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads(args.receipt.read_text())
    except (OSError, UnicodeError, ValueError):
        record = None
    result = score(record, args.host, args.revision)
    print(result)
    return {"PASS": 0, "FAIL": 1, "UNSCORABLE": 2}[result]


if __name__ == "__main__":
    raise SystemExit(main())
