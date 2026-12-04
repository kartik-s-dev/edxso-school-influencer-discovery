# Live Assignment Status

Updated: 2026-12-04

## Requirement Status

| Requirement | Status | Evidence / limitation |
|---|---|---|
| Phrase input | Verified | Streamlit input implemented; phrase is used for semantic ranking of supplied records, not live LinkedIn search. |
| Five-post discovery | Partial | Exactly five supplied posts are validated and displayed. Live phrase-based LinkedIn discovery is not implemented. |
| Post metadata | Verified for supplied data | Post URL, author, date and snippet are required and displayed. Source authenticity is not independently verified. |
| Commenter extraction | Partial | Commenters with valid profile URLs are processed. Completeness depends on the supplied dataset. |
| Deduplication | Verified | Profiles are merged by profile URL. |
| Post-to-commenter traceability | Verified | Source post URLs are retained and included in exports. |
| Profile enrichment | Partial | Supplied name, role, organisation, location and bio are accepted. No automatic external enrichment connector. |
| AI/ML ranking | Verified | Sentence Transformers embeddings and cosine similarity are implemented. Scores are similarity estimates, not probabilities. |
| School-ecosystem indicators | Verified | Text-based evidence cues are displayed; credentials are not independently verified. |
| Explanations | Verified | Ranking explanations include similarity estimates and detected indicators; profiles without professional-context evidence receive an insufficient-information explanation and no numeric score. |
| CSV export | Verified in live app | User downloaded and inspected the CSV from the deployed synthetic-fixture workflow. CSV formula-injection sanitisation is implemented and tested. |
| JSON export | Verified in live app | User downloaded and inspected the JSON; it includes five posts, five synthetic commenters and collection notes for the fixture. |
| Automated tests | Verified | Latest user-reported test run after profile-evidence scoring fix: 38 passed in 11.04 seconds. |
| Dependency consistency | Verified | `pip check` reported no broken requirements. |
| Python environment | Verified | Python 3.13.5 in the development environment. |
| Streamlit application | Verified | Local app was exercised; deployed app was opened and its updated provenance/limitations section was verified by the user. |
| Upload validation | Verified in code/tests | JSON upload is capped at 10 MB; connector rejects payloads above the limit. |
| CSV formula safety | Verified in code/tests | Untrusted text values beginning with spreadsheet formula prefixes are neutralised in CSV exports. |
| Local setup instructions | Present | README documents Windows PowerShell setup. |
| GitHub repository | Verified | Public repository: https://github.com/kartik-s-dev/edxso-school-influencer-discovery |
| Technical note | Present | Architecture, data access, AI method, ranking, limitations, privacy and setup documented. |
| Demo script | Present | 7-minute walkthrough documented; a screen recording has not been confirmed. |
| Deployment | Verified | https://edxso-influencer-discovery.streamlit.app/ |

## Current Deployed Demo Dataset

- Dataset type: SYNTHETIC TEST DATA.
- Five fictional post records and five fictional commenter profiles.
- URLs use the reserved `.invalid` domain and are non-working placeholders.
- Fixture dates are fictional test dates, not LinkedIn publication dates.
- The deployed demo is evidence that the application workflow and exports operate; it is not evidence of live LinkedIn discovery or real-world extraction accuracy.

## Separately Supplied Manual Dataset

- Five user-supplied LinkedIn post records.
- Four unique commenter profiles with profile URLs.
- Three unresolved records are documented in `collection_notes.excluded_records` and excluded from structured AI ranking.
- Post dates are approximate conversions from LinkedIn relative-date labels observed on 2026-12-03; exact dates are not independently verified.
- Supplied commenter records represent visible manually collected records, not a confirmed complete list of all comments.
- This dataset must not be described as a complete or independently verified commenter list.

## Confirmed Data Access Limitations

- No live LinkedIn phrase-based post search is implemented.
- No live LinkedIn comment retrieval is implemented.
- No authorised API/provider connector or credentials were supplied.
- The app accepts a user-supplied JSON dataset or clearly labelled synthetic fixture.
- The app cannot independently establish that supplied posts are the five most recent or that commenter lists are complete.
- Data authorisation and completeness of user-uploaded records are not independently verified.
- The sample fixture must never be presented as genuine LinkedIn activity.

## Verified Engineering Evidence

- Latest user-reported automated test suite after profile-evidence scoring fix: 38 passed in 11.04 seconds.
- `pip check`: no broken requirements.
- `git diff --check`: clean at the time of the security patch.
- Security changes committed: CSV formula sanitisation and 10 MB JSON upload validation.
- Provenance/limitations UI update committed and verified in the deployed app.
- User inspected downloaded CSV and JSON exports from the deployed synthetic fixture.
- Repository includes README, technical note, data schema, demo script, tests and sample data.

## Remaining Work

1. Record the 5–10 minute demo; the script exists, but a recording has not been confirmed.
2. Run one final clean-environment setup and acceptance test from the current repository state.
3. Re-run the full test suite against the exact final commit and capture the output.
4. Review all documentation for consistency and remove stale claims.
5. Confirm the final Git working tree is clean and the deployed app corresponds to the final commit.
6. Submit the repository, deployed URL, demo recording and technical note.

## Honest Completion Statement

The deployed Streamlit MVP, supplied-data processing workflow, embedding-based ranking, traceable CSV/JSON exports, provenance disclosures, upload-size validation, CSV formula sanitisation, automated tests and core documentation are implemented.

The deployed demonstration currently uses synthetic test data. A separate manually supplied dataset exists but has incomplete/unverified commenter coverage and approximate post dates.

Live LinkedIn phrase-based discovery and live comment retrieval are not implemented. The project must not be represented as a fully automated live LinkedIn discovery system.


## Third-Party Provider Assessment

- No provider is currently approved or integrated.
- Nexscope's documented keyword search is best-effort and its public comment preview is not a complete paginated commenter list; it does not meet the assignment's all-commenters requirement.
- Woodpecker's documented collection starts from known post URLs; phrase-based post discovery is not documented, so it is not a complete end-to-end solution.
- Bright Data's advertised anti-bot/CAPTCHA bypass approach is not selected for this project.
- A future provider must supply written evidence for lawful collection, permitted use/redistribution, five-recent-post search, complete commenter pagination, profile URLs, traceability, retention/deletion, and API access.
- Decision: retain authorised JSON ingestion and synthetic fixture. Do not imply live discovery or complete comment extraction.

Assessment details and references: see [TECHNICAL_NOTE.md, section 11](TECHNICAL_NOTE.md#11-third-party-provider-assessment-2026-12-04).
