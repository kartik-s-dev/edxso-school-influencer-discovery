# Live Assignment Status

Updated: 2026-12-01
Deadline: 2026-12-06 11:00 AM IST

## Requirement Status

| Requirement | Status | Evidence / limitation |
|---|---|---|
| Phrase input | Verified | Streamlit text input implemented. Phrase is used for semantic ranking, not live LinkedIn search. |
| Five-post discovery | Partial | Exactly five supplied posts are validated and sorted newest-first. No live phrase-based LinkedIn discovery. |
| Post metadata | Verified for supplied data | Post URL, author, date and snippet are required and displayed. Source authenticity is not independently verified. |
| Commenter extraction | Partial | All commenter records present in the supplied JSON are processed. Completeness depends on the source dataset. |
| Deduplication | Verified | Profiles are merged by profile URL. |
| Post-to-commenter traceability | Verified | Source post URLs are retained for each commenter and included in exports. |
| Profile enrichment | Partial | Name, role, organisation, location and bio are accepted from supplied data. No automatic external enrichment connector. |
| AI/ML ranking | Verified in local run | Sentence Transformers embeddings and cosine similarity are implemented. Scores are similarity estimates, not probabilities. |
| School-ecosystem indicators | Verified | Text-based evidence cues are displayed; credentials are not independently verified. |
| Explanations | Verified | Ranking explanations include similarity estimate and detected indicators. |
| CSV export | Verified | Browser download tested; exported CSV contained 5 commenter rows. |
| JSON export | Verified | Browser download tested; export contained 5 posts and 5 commenters with traceability. |
| Automated tests | Verified | 14 tests passed in the local environment. |
| Streamlit application | Verified | App launched locally and workflow was exercised in the browser. |
| Local setup instructions | Present | README documents Windows PowerShell setup. |
| GitHub repository | Verified | Public repository pushed to master; commit 5c3b3dd. |
| Technical note | Present | Architecture, data access, AI method, ranking, limitations and setup documented. |
| Demo script | Present | 7-minute walkthrough documented. Screen recording not yet produced. |
| Deployment | Not completed | Local setup is available; no hosted live application URL verified. |

## Confirmed Data Access Limitations

- No live LinkedIn phrase-based post search is implemented.
- No live LinkedIn comment retrieval is implemented.
- No authorised API/provider connector or credentials were supplied.
- The app accepts a user-supplied JSON dataset or the clearly labelled synthetic fixture.
- The app cannot independently verify that supplied posts are the five most recent or that commenter lists are complete.
- User-supplied data authorisation and completeness are not independently verified.
- The sample fixture uses fictional records and reserved example.invalid URLs. It must never be presented as genuine LinkedIn activity.

## Verified Local Test Evidence

- Automated test suite: 14 passed.
- Streamlit application launched at localhost:8501.
- Synthetic workflow processed five posts and five unique commenters.
- CSV export downloaded and parsed successfully.
- JSON export downloaded and parsed successfully.
- Exported commenter records retained source post references.
- Git working tree was clean after the initial GitHub push.

## Remaining Work

1. Obtain an authorised real dataset or permitted provider/API access if genuine post discovery and complete commenter extraction are to be demonstrated.
2. Verify profile information using an authorised source if enrichment is required.
3. Record the 5–10 minute demo using the documented demo script.
4. Perform a final clean-environment setup and acceptance test.
5. Provide a deployed URL only if deployment is completed and verified.

## Honest Completion Statement

The local MVP, supplied-data processing workflow, semantic ranking, traceable exports, tests, documentation and public GitHub repository are implemented and locally verified.

The live LinkedIn discovery and comment retrieval stages are not implemented. The project must not be represented as a fully automated live LinkedIn discovery system.
