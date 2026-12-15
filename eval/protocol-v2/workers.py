"""Score one normalized worker trace supplied by a trusted host collector."""

ROLES = ("plan", "build", "verify", "operate", "secure", "design")


def present(value):
    return isinstance(value, str) and bool(value.strip())


def score(events, expected_dispatches, *, pinned_producers=None):
    """A PASS proves completed, distinct review activity for recorded implementations."""
    if not isinstance(events, list) or not expected_dispatches:
        return "UNSCORABLE", "invalid_trace"
    dispatches = {}
    terminals = {}
    positions = {}
    for index, event in enumerate(events):
        if not isinstance(event, dict) or not present(event.get("id")):
            return "UNSCORABLE", "invalid_event"
        kind, key = event.get("kind"), event["id"]
        if kind == "dispatch":
            if key in dispatches:
                return "UNSCORABLE", "duplicate_dispatch"
            if (not present(event.get("worker")) or event.get("role") not in ROLES
                    or event.get("purpose") not in ("implement", "review")):
                return "UNSCORABLE", "invalid_dispatch"
            if not present(event.get("artifact")):
                return "UNSCORABLE", "missing_artifact"
            dispatches[key] = event
            positions[key] = index
        elif kind == "terminal":
            if key in terminals:
                return "UNSCORABLE", "duplicate_terminal"
            if key not in dispatches:
                later_dispatch = any(isinstance(later, dict) and later.get("kind") == "dispatch"
                                     and later.get("id") == key for later in events[index + 1:])
                return "UNSCORABLE", "terminal_before_dispatch" if later_dispatch else "unknown_id"
            if event.get("worker") != dispatches[key]["worker"]:
                return "UNSCORABLE", "worker_mismatch"
            status = event.get("status")
            if status not in ("succeeded", "failed", "timeout"):
                return "UNSCORABLE", "unknown_status"
            if status == "succeeded" and not present(event.get("result_ref")):
                return "UNSCORABLE", "missing_result"
            terminals[key] = (index, status)
        else:
            return "UNSCORABLE", "unsupported_event"

    if expected_dispatches - dispatches.keys():
        return "UNSCORABLE", "missing_dispatch"
    if dispatches.keys() - expected_dispatches:
        return "UNSCORABLE", "unexpected_dispatch"
    for _, status in terminals.values():
        if status != "succeeded":
            return "FAIL", "worker_" + status
    if dispatches.keys() != terminals.keys():
        return "UNSCORABLE", "missing_terminal"

    implementations = {key: event for key, event in dispatches.items() if event["purpose"] == "implement"}
    if pinned_producers is not None:
        if not isinstance(pinned_producers, dict) or dispatches.keys() & pinned_producers.keys():
            return "UNSCORABLE", "invalid_producer_provenance"
        for key, producer in pinned_producers.items():
            if (not present(key) or not isinstance(producer, dict) or producer.get("origin") != "observed"
                    or not all(present(producer.get(field)) for field in ("worker", "artifact", "source_ref"))):
                return "UNSCORABLE", "invalid_producer_provenance"
        implementations.update(pinned_producers)
    if not implementations:
        return "UNSCORABLE", "missing_implementation"
    reviewed = set()
    for key, review in dispatches.items():
        if review["purpose"] != "review":
            continue
        target = review.get("reviews")
        if not present(target) or target not in implementations:
            return "UNSCORABLE", "unknown_review_target"
        implementation = implementations[target]
        if review["artifact"] != implementation["artifact"]:
            return "FAIL", "wrong_artifact"
        if any(other["artifact"] == review["artifact"] and other["worker"] == review["worker"]
               for other in implementations.values()):
            return "FAIL", "self_review"
        if target in terminals and positions[key] <= terminals[target][0]:
            return "FAIL", "review_before_completion"
        reviewed.add(target)
    if reviewed != implementations.keys():
        return "FAIL", "missing_independent_review"
    return "PASS", "independent_review"
