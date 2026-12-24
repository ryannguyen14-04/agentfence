# AgentFence

Check agent actions against role permissions and record each decision in a local audit log.

**Python 3.10+ · Standard library** · Project milestone November 2026

## Run locally

From the repository directory, run

~~~sh
python agentfence.py
python -m unittest -v
~~~

## What to check

Run nine simulated requests. Only readers and editors can view records, and only editors can draft. Sending is always denied. The caller supplies a simulated role. A production system would need authenticated identities.

---

Standalone reconstruction using sample inputs. [More projects by Ryan Nguyen](https://github.com/ryannguyen14-04)
