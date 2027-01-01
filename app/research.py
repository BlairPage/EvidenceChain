"""Recovered browser catalog, with explicitly reconstructed claim mapping."""
from pathlib import Path
import json
from collections import Counter

EVIDENCE = json.loads(Path(__file__).with_name("evidence.json").read_text(encoding="utf-8"))
CLAIMS = [
    {"id": "cia-experiments", "title": "CIA conducted unethical behavioral experiments", "status": "supported", "evidence_ids": ["mkultra"], "limitation": "Historical documentation does not demonstrate a modern operational system."},
    {"id": "rf-auditory-effect", "title": "Pulsed RF can induce perceived sounds under studied conditions", "status": "supported", "evidence_ids": ["microwave-auditory"], "limitation": "The laboratory effect does not establish covert speech delivery."},
    {"id": "satellite-v2k-system", "title": "Integrated operational satellite voice-to-skull system", "status": "unverified", "evidence_ids": ["microwave-auditory", "directed-energy", "satcom", "ahi-assessment", "satellite-v2k"], "limitation": "Independent replication and authenticated operational evidence are missing."},
    {"id": "remote-thought-decoding", "title": "SIGINT databases can decode arbitrary thoughts remotely", "status": "unverified", "evidence_ids": ["xkeyscore", "remote-thoughts"], "limitation": "Public reporting does not establish a neural interface or remote thought decoding."},
]

def search_evidence(q="", status=None, domain=None):
    needle = q.strip().casefold()
    return [record for record in EVIDENCE
            if (status is None or record["status"] == status)
            and (domain is None or record["domain"].casefold() == domain.casefold())
            and needle in " ".join([record["id"], record["title"], record["domain"], record["summary"]]).casefold()]

def summary():
    return {"evidence_status_counts": dict(Counter(x["status"] for x in EVIDENCE)),
            "evidence_count": len(EVIDENCE), "claim_count": len(CLAIMS),
            "claim_status_counts": dict(Counter(x["status"] for x in CLAIMS)),
            "note": "Unverified dependencies prevent asserting an integrated operational capability."}

def graph():
    nodes = [{"id": x["id"], "type": "evidence", "title": x["title"], "status": x["status"]} for x in EVIDENCE]
    nodes += [{"id": x["id"], "type": "claim", "title": x["title"], "status": x["status"]} for x in CLAIMS]
    edges = [{"source": eid, "target": x["id"], "relation": "references", "claim_status": x["status"]}
             for x in CLAIMS for eid in x["evidence_ids"]]
    return {"nodes": nodes, "edges": edges, "note": "References are not proof of causation."}
