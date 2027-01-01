# EvidenceChain MAX

Public-source research explorer: evidence quality, historical records, RF science, and clear distinctions between documented science and unverified claims.

**[Launch the interactive research explorer](https://blairpage.github.io/EvidenceChain/)**

## Run the static site

Open `index.html` or serve this directory with `python -m http.server 8080`. GitHub Pages: select the main branch and root directory under Settings → Pages. Search and filter the eight evidence records, review the claim map, and use the educational RF model.

## Run the reconstructed API locally

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs for Swagger UI. GitHub Pages serves only the static explorer; the Python API is not hosted there.

| Method | Path | Purpose |
|---|---|---|
| GET | /api/health | Version and health |
| GET | /api/evidence | Optional q, status and domain filters |
| GET | /api/evidence/{evidence_id} | Evidence record |
| GET | /api/claims | Four claim descriptions |
| GET | /api/claims/{claim_id} | Claim and referenced evidence |
| GET | /api/summary | Evidence and claim coverage |
| GET | /api/graph | Nodes and evidence references |
| POST | /api/models/rf | Educational free-space equations |

RF request example: `{"frequency_mhz":1000,"distance_km":1}`. Equations describe idealized propagation only, not biological exposure or targeting.

```sh
python -m unittest discover -s tests -v
```

Docker: `docker build -t evidencechain .`, then `docker run --rm -p 8000:8000 evidencechain`.

## Recovery provenance

The original saved homepage was recovered from the December 31, 2026 refreshed repository backup, Part 05. The evidence catalog and original interactive player code are preserved. The missing Python API, claim mappings, two infographic images, CI configuration, Docker configuration, tests and this README are best-effort reconstructions from the behavior and descriptions in the homepage. The diagrams are replacements, not the original PNGs. Source links and descriptions are inherited from the saved page; no current external source verification was performed.

The project is an independent public-source research interface. Historical programs and physical phenomena do not establish integrated operational satellite-based mind control, remote thought decoding, or access to classified systems. This project provides no such access, surveillance, or targeting capability.
