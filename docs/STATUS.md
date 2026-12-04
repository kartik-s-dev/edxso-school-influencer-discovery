# Live Assignment Status

Updated: 2026-12-04

## Latest verified evidence

- User-reported automated tests: 38 passed in 2.63 seconds after pulling commit 192f5a5.
- git diff --check returned no errors in the same local verification sequence.
- git status --short was blank in that sequence, indicating a clean working tree at that time.
- Deployed synthetic-fixture CSV was downloaded and parsed with PowerShell: 5 rows and 10 columns. All five rows contained an explanation and post traceability.
- Deployed synthetic-fixture JSON was downloaded and parsed as UTF-8: phrase K12 B2B Sales, 5 posts, 5 commenters. All five commenters had profile URLs and traceability URLs matching the supplied post URLs.
- PowerShell initially displayed the em dash incorrectly; after setting the console to UTF-8, the source label displayed correctly. No application-code encoding change was required.

## Requirement status

| Requirement | Status | Evidence / limitation |
|---|---|---|
| Phrase input | Verified | Phrase is used for semantic ranking of supplied records, not live LinkedIn search. |
| Five-post discovery | Partial | Exactly five supplied posts are validated and displayed. Live phrase-based LinkedIn discovery is not implemented. |
| Post metadata | Verified for supplied data | Post URL, author, date and snippet are required and displayed. Source authenticity is not independently verified. |
| Commenter extraction | Partial | Commenters with valid profile URLs are processed. Completeness depends on the supplied dataset. |
| Deduplication | Verified | Profiles are merged by profile URL. |
| Post-to-commenter traceability | Verified | Source post URLs are retained and included in exports. |
| Profile enrichment | Partial | Supplied profile fields are accepted. No automatic external enrichment connector. |
| AI/ML ranking | Verified | Sentence Transformers embeddings and cosine similarity are implemented. Scores are similarity estimates, not probabilities. |
| School-ecosystem indicators | Verified | Text-based evidence cues are displayed; credentials are not independently verified. |
| Explanations | Verified | Similarity estimates and indicators are explained; profiles without professional-context evidence receive no numeric score. |
| CSV export | Verified in live app | Downloaded file parsed and structurally checked as above. |
| JSON export | Verified in live app | Downloaded file parsed and structurally checked as above. |
| Automated tests | Verified | 38 passed in 2.63 seconds, user-reported. |
| Upload validation | Verified in code/tests | JSON upload is capped at 10 MB. |
| CSV formula safety | Verified in code/tests | Formula-like untrusted text is neutralised. |
| Local setup instructions | Present | README documents Windows PowerShell setup. |
| GitHub repository | Present | https://github.com/kartik-s-dev/edxso-school-influencer-discovery |
| Technical note | Present | Architecture, data access, AI method, ranking, limitations, privacy and setup documented. |
| Demo script | Present | Seven-minute walkthrough documented; screen recording not confirmed. |
| Deployment | Previously verified | https://edxso-influencer-discovery.streamlit.app/; exact deployed commit not independently checked in this audit. |

## Data limitations

- The deployed demo uses five fictional posts and five fictional commenter profiles with reserved example.invalid URLs and fictional dates.
- A separate manually supplied dataset contains five post records, four unique commenter profiles with profile URLs, and three unresolved records. Its dates are approximate and its commenter coverage is not confirmed complete.
- No live LinkedIn phrase-based post search or live comment retrieval is implemented.
- No authorised API/provider connector or credentials were supplied.
- The app cannot establish that supplied posts are the five most recent or that commenter lists are complete.
- User-supplied data authorisation and completeness are not independently verified.

## Remaining work

1. Record the 5–10 minute demo; the script exists, but a screen recording has not been confirmed.
2. Run a clean-environment setup and acceptance test from the exact final repository commit.
3. Confirm the deployed Streamlit app corresponds to the final repository commit.
4. Review documentation after the final local acceptance test.
5. Submit the repository, deployed URL, demo recording and technical note.

## Honest completion statement

The Streamlit MVP, supplied-data processing workflow, embedding-based ranking, traceable CSV/JSON exports, provenance disclosures, upload-size validation, CSV formula sanitisation, automated tests and core documentation are implemented. The deployed demonstration uses synthetic test data. Live LinkedIn phrase-based discovery and live comment retrieval are not implemented; the project must not be represented as a fully automated live LinkedIn discovery system.

## Third-party provider assessment

No provider is currently approved or integrated. Nexscope's documented comment preview is not a complete paginated commenter list; Woodpecker's documented collection starts from known post URLs and does not document phrase-based discovery; Bright Data's advertised CAPTCHA/anti-bot bypass approach is not selected. Retain authorised JSON ingestion unless a provider supplies written evidence for lawful collection, permitted use, complete commenter pagination, traceability, retention/deletion and API access. See TECHNICAL_NOTE.md, section 11.
