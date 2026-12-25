# AgentFence

Check agent actions against role permissions and record each decision in a local audit log.

**Python 3.12 · Standard library** · Project milestone November 2026

## Version 2 · Persistent decisions

Run `python ledger.py` for a temporary demonstration. The optional local API keeps decisions in audit.db. Logs contain a timestamp, normalized labels and an allow/deny flag. The simulated caller chooses its own role. Keep this demo on loopback and use fictional data only.

~~~sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn api:app --host 127.0.0.1
~~~

Open [the interactive API documentation](http://127.0.0.1:8000/docs). POST a decision with `{"role":"reader","action":"send"}` to /decisions and expect allowed to be false. GET /decisions returns the newest records first.

For Docker, run `docker build -t agentfence .` then `docker run --rm -p 127.0.0.1:8000:8000 -v agent-log:/data agentfence`.

## Run the original simulator

From the repository directory, run

~~~sh
python agentfence.py
python -m unittest -v
~~~

## What to check

Run nine simulated requests. Only readers and editors can view records, and only editors can draft. Sending is always denied. The caller supplies a simulated role. A production system would need authenticated identities.

## Data flow

```mermaid
flowchart LR
  A["Role and action"] --> B["Permission check"] --> C["SQLite audit record"]
```

## Validation

Nine decisions produced three approvals and six denials. Six core tests passed locally.

## Design decision

Unknown inputs can leak arbitrary text into logs. The ledger stores known labels and maps everything else to unknown.

## Next step

Derive roles from verified identities before allowing any live tool calls.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
