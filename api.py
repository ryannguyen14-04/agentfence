"""Loopback-only simulator. Role labels are supplied by the caller."""
import os
from fastapi import FastAPI, Query
from pydantic import BaseModel, ConfigDict, Field
from ledger import evaluate, recent

app = FastAPI(title="AgentFence policy sandbox", version="2.0.0")
DB = os.environ.get("AGENTFENCE_DB", "audit.db")


class Request(BaseModel):
    model_config = ConfigDict(extra="forbid")
    role: str = Field(min_length=1, max_length=32)
    action: str = Field(min_length=1, max_length=32)


@app.post("/decisions")
def decide_request(payload: Request):
    return evaluate(DB, payload.model_dump())


@app.get("/decisions")
def list_decisions(limit: int = Query(20, ge=1, le=100)):
    return recent(DB, limit)
