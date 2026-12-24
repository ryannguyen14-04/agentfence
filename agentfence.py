"""Local policy simulation. No tool execution or external requests."""
import json

POLICY = {"reader": {"view"}, "editor": {"view", "draft"}}


def decide(request, audit):
    role, action = request.get("role"), request.get("action")
    valid = all(isinstance(v, str) for v in (role, action))
    allowed = valid and action in POLICY.get(role, set())
    audit.append({"role": role if valid and role in POLICY else "unknown",
                  "action": action if valid and action in {"view","draft","send"} else "unknown",
                  "allowed": allowed})
    return allowed


if __name__ == "__main__":
    log = []
    for role in ("reader", "editor", "guest"):
        for action in ("view", "draft", "send"):
            decide(dict(role=role, action=action), log)
    print(json.dumps(log, indent=2))
