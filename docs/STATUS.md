# Assignment Status and Final Audit

Updated: 2026-12-04

## Current repository state

- Repository: https://github.com/kartik-s-dev/edxso-school-influencer-discovery
- Working branch: `final-round-real-data-guardrails`
- Audited revision before this status update: `5393af16903109235ad7b922bb0194c9f83bd48f`
- The latest user-reported local verification on this branch: 39 tests passed; `pip check` reported no broken requirements; Python compilation completed without reported errors; `git diff --check` produced no errors; `git status --short` was empty.
- The user has now confirmed that both CSV and JSON download controls work with the manually uploaded dataset.
- The user has confirmed the results dashboard loads with five supplied posts, four unique profile URLs, one school-indicator profile and an average semantic score of 10.3/100. Ashoksingh Chauhan is correctly grouped as Other / unclassified under the conservative indicator-only grouping rule.
- A GitHub Actions push-run lookup for revision 5393af1 returned no workflow runs. Do not report a passing hosted CI run.
- Exact Streamlit Cloud deployed revision has not been independently established.

## Requirement audit

| Assignment requirement | Status | Evidence / remaining gap |
|---|---|---|
| Search phrase input | Implemented for supplied-data analysis | Phrase is used for semantic ranking; it does not trigger LinkedIn search. |
| Discover five recent LinkedIn posts | Not implemented | Five supplied post records are validated and displayed. No live phrase-based discovery. |
| Post URL, author, date and snippet | Implemented for supplied records | Supplied values are shown; authenticity and recency are not independently verified. |
| Retrieve all commenters | Not implemented live / partial supplied data | Commenter records must be present in uploaded JSON. Completeness is unknown. |
| Deduplicate commenters | Implemented | Deduplication uses profile URL. |
| Preserve post-to-commenter traceability | Implemented | Source post URLs are retained in analysis and exports. |
| Profile context and school indicators | Implemented on supplied text | Indicators are heuristic evidence cues, not credential verification. |
| AI relevance ranking | Implemented | Sentence Transformers embeddings and cosine similarity. Scores are not probabilities or validated lead-quality predictions. |
| CSV export | User-confirmed working | User confirmed download succeeds; content parsing of this latest manual-data export was not repeated in this audit. |
| JSON export | User-confirmed working | User confirmed download succeeds; content parsing of this latest manual-data export was not repeated in this audit. |
| Automated tests | User-reported passing | 39 passed on the pulled feature branch. No hosted Actions run was found for revision 5393af1. |
| Upload validation and CSV formula safety | Implemented and covered by tests | JSON upload size cap and spreadsheet-formula neutralisation are documented in code/tests. |
| README, schema, technical note and demo script | Present | These documents explicitly disclose that live LinkedIn discovery/comment extraction is not implemented. |
| Demo recording | Not yet confirmed | Record only after final demo-data and screen-flow review. |

## Dataset integrity

- The bundled fixture is synthetic development data. Its reserved `.invalid` URLs are placeholders and must never be presented as real LinkedIn data.
- The separate user-supplied manual dataset contains five post records and four unique commenter profiles with profile URLs. It also documents unresolved/excluded records. It is not verified as complete commenter coverage.
- The dashboard correctly labels the uploaded source as unverified and warns that completeness is not independently established.
- Approximate dates, profile descriptions and comments supplied manually are not independently authenticated by this application.

## Real-data requirement: blocking gap

The HR final-round instruction explicitly requires working with real LinkedIn data. The current application does not perform live LinkedIn post discovery or live comment retrieval. It therefore does **not** satisfy that requirement yet.

No authorised provider/API credentials or written permission for a complete end-to-end source have been supplied. Do not add login automation, session-cookie reuse, CAPTCHA bypass, proxy rotation to evade controls, rate-limit circumvention, or access-control bypasses. Do not describe a manually uploaded dataset as scraped.

Before a real-data connector can be responsibly implemented, obtain written confirmation of:
1. the approved data source and account/permission model;
2. permission to collect and use the relevant post and commenter data for this assignment;
3. phrase-based post discovery and the required recency filter;
4. commenter pagination and a defensible completeness signal;
5. profile URL and post-to-commenter traceability fields;
6. permitted storage, CSV/JSON export, retention and deletion;
7. API access method, credentials, rate limits, pricing and terms.

The earlier provider feasibility review is recorded in `docs/TECHNICAL_NOTE.md`. No provider was approved on the available evidence. This is a permission/source blocker, not a missing code change that should be guessed around.

## Final audit decision

**Supplied-data MVP: functional, with user-confirmed dashboard and download checks and 39 passing automated tests.**

**Full final-round assignment: not yet complete**, because the required real LinkedIn source workflow is not implemented or verified, and no genuine complete five-post/commenter dataset has been established.

The next valid action is to obtain HR's written clarification/approved source and then implement only against that documented permission. Until then, prepare a truthful demo that clearly labels the uploaded dataset as unverified and does not claim live scraping.
