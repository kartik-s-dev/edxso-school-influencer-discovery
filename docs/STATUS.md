# Live Assignment Status

Updated: 2026-11-30 (execution environment time)
Deadline: 2026-12-06 11:00 IST

| Requirement | Status | Evidence / blocker |
|---|---|---|
| Phrase input | In Progress | Implemented in `app.py`; Streamlit runtime not launch-tested because dependency installation is blocked by DNS |
| Five-post discovery | Blocked (external data) | Five-post supplied-data path implemented; no authorised LinkedIn API/provider credentials or genuine dataset supplied |
| Post metadata | In Progress | Schema and validation require URL, author, date and snippet; genuine source data pending |
| Commenter extraction | In Progress | Nested commenter ingestion implemented; genuine complete comment data pending |
| Deduplication | Verified | 7 unit tests pass; duplicate profiles merge by profile URL |
| Traceability | Verified | Source post URLs retained for each unique commenter; integration check passed |
| Profile enrichment | In Progress | Name, role, organisation, location and bio fields supported; no external enrichment connector |
| AI classification | In Progress | Sentence Transformers implementation written; model runtime blocked by package/network availability |
| Ranking | In Progress | Cosine-similarity ranking implemented; test encoder integration passed, production model not run |
| Explanations | Verified (logic) | Similarity and evidence indicators emitted by tested ranking pipeline |
| CSV export | Verified (core integration) | Generated and parsed 5-row CSV in integration check; UI download not browser-tested |
| JSON export | Verified (core integration) | Generated and parsed JSON with all 5 posts in integration check |
| End-to-end application | In Progress | Core pipeline integration passed; Streamlit UI launch blocked by missing dependency |
| Security review | In Progress | No scraping, login automation or secrets; privacy notes included; production data governance still required |
| Deployment/local setup | In Progress | Windows PowerShell local setup documented; app launch not verified in this offline runtime |
| README | Verified | Setup, data access, AI method and limitations documented |
| Technical note | Verified | Architecture, retrieval constraints, ranking and privacy documented |
| Demo | In Progress | 7-minute demo script created; recording not produced |
| GitHub repository | Blocked | Local Git repository can be created; no GitHub remote/account authorisation supplied |

## Current external blockers

1. No authorised LinkedIn API/provider credentials or genuine five-post dataset. The compliant manual/JSON ingestion path is implemented.
2. Package installation failed because this environment could not resolve the package repository. Install `requirements.txt` on the user's Windows machine with internet access.
3. No GitHub remote/authentication or deployment credentials supplied. Local source and setup package can be delivered without these.
