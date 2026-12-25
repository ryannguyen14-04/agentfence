"""Persist sanitized policy decisions. Never store raw requests."""
import sqlite3
from contextlib import closing
from agentfence import decide


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP,
        role TEXT NOT NULL, action TEXT NOT NULL, allowed INTEGER CHECK(allowed IN (0,1))
    )""")
    return db


def evaluate(path, request):
    if not isinstance(request, dict):
        raise TypeError("Expected a request object")
    log = []
    decide(request, log)
    with closing(connect(path)) as db, db:
        row = db.execute("INSERT INTO events(role,action,allowed) VALUES(:role,:action,:allowed)", log[0])
        return {"id": row.lastrowid, **log[0]}


def recent(path, limit=20):
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("Expected 1 to 100 rows")
    with closing(connect(path)) as db:
        return [dict(r) for r in db.execute("SELECT * FROM events ORDER BY id DESC LIMIT ?", (limit,))]


if __name__ == "__main__":
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "sample.db"
        for role in ("reader", "editor", "unknown"):
            for action in ("view", "draft", "send"):
                evaluate(path, {"role": role, "action": action})
        rows = recent(path)
        print(f"{len(rows)} decisions | {sum(r['allowed'] for r in rows)} allowed")
