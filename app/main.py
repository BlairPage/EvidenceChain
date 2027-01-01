"""Reconstructed API matching the recovered homepage's documented routes."""
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .research import EVIDENCE, CLAIMS, search_evidence, graph, summary
from .physics import rf_model

app = FastAPI(title="EvidenceChain MAX", version="1.0.0-recovery", description="Public-source evidence and educational models. Reconstructed from the saved homepage.")

class RFInput(BaseModel):
    frequency_mhz: float = Field(gt=0, le=100000, allow_inf_nan=False)
    distance_km: float = Field(gt=0, le=1000000, allow_inf_nan=False)

@app.get("/api/health")
def health():
    return {"status": "ok", "version": app.version, "reconstructed": True}

@app.get("/api/evidence")
def evidence(q: str = "", status: Literal["established", "assessed", "reported", "unverified"] | None = None, domain: str | None = None):
    return search_evidence(q, status, domain)

@app.get("/api/evidence/{evidence_id}")
def evidence_detail(evidence_id: str):
    result = next((x for x in EVIDENCE if x["id"] == evidence_id), None)
    if result is None:
        raise HTTPException(404, "Evidence record not found")
    return result

@app.get("/api/claims")
def claims():
    return CLAIMS

@app.get("/api/claims/{claim_id}")
def claim_detail(claim_id: str):
    result = next((x for x in CLAIMS if x["id"] == claim_id), None)
    if result is None:
        raise HTTPException(404, "Claim not found")
    return {**result, "evidence": [x for x in EVIDENCE if x["id"] in result["evidence_ids"]]}

@app.get("/api/summary")
def coverage():
    return summary()

@app.get("/api/graph")
def evidence_graph():
    return graph()

@app.post("/api/models/rf")
def model(payload: RFInput):
    return rf_model(payload.frequency_mhz, payload.distance_km)
