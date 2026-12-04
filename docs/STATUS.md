# Live Assignment Status

Updated: 2026-12-04 (feature-branch verification; category fix included)

## Latest verified evidence

- Latest user-reported local verification after pulling commit c5473fd: 39 tests passed in 3.64 seconds; `pip check` reported no broken requirements. `py_compile` was included in the requested command sequence, but no separate output was supplied, so syntax-check success is not independently recorded here. The local working tree state and deployed commit identity have not been rechecked for this feature branch.
- `pip check` reported no broken requirements on the current pulled feature branch.
- `git diff --check` and working-tree cleanliness have not yet been reverified on this feature branch.
- Deployed synthetic-fixture CSV was downloaded and parsed with PowerShell: 5 rows and 10 columns. All five rows contained an explanation and post traceability.
- Deployed synthetic-fixture JSON was downloaded and parsed as UTF-8: phrase K12 B2B Sales, 5 posts, 5 commenters. All five commenters had profile URLs and traceability URLs matching the supplied post URLs.
- PowerShell initially displayed the em dash incorrectly; after setting the console to UTF-8, the source label displayed correctly. No application-code encoding change was required.

- Earlier acceptance runs (historical): 38 tests passed on earlier revisions. The current feature-branch run after commit c5473fd is 39 passed in 3.64 seconds.
- Deployed interactive app: user confirmed all five browser checks passed â€” page loads, synthetic dataset selection works, ranking runs for `K12 B2B Sales`, five posts/five synthetic commenters render, and both CSV and JSON downloads work.
- The live app URL and both `/_stcore/health` and `/_stcore/host-config` returned HTTP 200 in a PowerShell request. However, both `/_stcore` paths returned HTML rather than a health/config payload, so those endpoint checks are inconclusive and are not counted as health-endpoint verification.
- Earlier repository-alignment check (historical): local and GitHub master were reported at `aa5ae43f00ebf97bf94996ec1ad93b8ee1133da0`. The current local and remote master commit is 46b9347. The exact Streamlit Cloud deployed commit remains unverified.

## Latest feature-branch code change

Commit `c5473fd` adds conservative profile grouping: dashboard categories are assigned only from explicit school-ecosystem indicator labels, not generic words such as `Founder`. A regression test covers generic-founder exclusion and explicit indicator categories. User-reported test run: 39 passed in 3.64 seconds. This verifies the automated suite, not the accuracy of the underlying text indicators on real-world profiles.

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
| Automated tests | Verified | 38 passed in 2.27 seconds on local commit 46b9347. |
| Upload validation | Verified in code/tests | JSON upload is capped at 10 MB. |
| CSV formula safety | Verified in code/tests | Formula-like untrusted text is neutralised. |
| Local setup instructions | Present | README documents Windows PowerShell setup. |
| GitHub repository | Present | https://github.com/kartik-s-dev/edxso-school-influencer-discovery |
| Technical note | Present | Architecture, data access, AI method, ranking, limitations, privacy and setup documented. |
| Demo script | Present | Seven-minute walkthrough documented; screen recording not confirmed. |
| Deployment | User-verified functional | User confirmed page load, dataset selection, ranking, five-post/five-commenter display and CSV/JSON downloads. Exact deployed commit is still not independently verified. |

## Data limitations

- The deployed demo uses five fictional posts and five fictional commenter profiles with reserved example.invalid URLs and fictional dates.
- A separate manually supplied dataset contains five post records, four unique commenter profiles with profile URLs, and three unresolved records. Its dates are approximate and its commenter coverage is not confirmed complete.
- No live LinkedIn phrase-based post search or live comment retrieval is implemented.
- No authorised API/provider connector or credentials were supplied.
- The app cannot establish that supplied posts are the five most recent or that commenter lists are complete.
- User-supplied data authorisation and completeness are not independently verified.

## Provider feasibility decision (2026-12-04)

A current documentation review does not identify a provider that can be safely integrated into this assignment's complete end-to-end workflow on the evidence available.

- **LinkedIn official Marketing API:** LinkedIn's current restricted-use guidance says member data and activity must not be used for sales/marketing prospect identification or lead creation, and member data cannot be exported from the application. That conflicts with this assignment's commenter discovery, ranking and CSV/JSON prospect export purpose. Do not build this workflow on the assumption that a personal developer account or ordinary API access permits it.
- **Nexscope:** Its keyword-search endpoint finds public posts through Google indexing, so results are best-effort rather than complete LinkedIn-native search. Its documented post endpoint exposes only the public comment preview and has no comment pagination. It therefore cannot satisfy the requirement to retrieve all commenters.
- **Woodpecker:** Its documented collection endpoint accepts already-known post URLs and collects commenter profile URLs/comment text asynchronously. However, its documentation says the resulting lists are available in the Woodpecker app and are not exposed as a separate public API resource. Phrase-based post discovery is not documented, and complete-comment coverage is not guaranteed in the reviewed docs. It is not currently a usable end-to-end API connector for this app.
- **Bright Data:** Its LinkedIn collection marketing advertises proxy rotation and CAPTCHA/anti-bot bypass. This project will not implement a workflow that relies on bypassing platform anti-bot or access controls.

**Decision:** No provider integration is approved at this stage. This is a documented feasibility/permission blocker, not a coding task that can responsibly be completed by guessing or bypassing controls. Continue the working authorised-JSON/manual-input workflow. Reconsider a provider only after written evidence confirms lawful collection, permitted use/export for this purpose, all-commenter pagination/completeness, post discovery, API result access, traceability, retention/deletion terms, pricing and rate limits.

Sources reviewed:
- LinkedIn restricted uses: https://learn.microsoft.com/en-us/linkedin/marketing/restricted-use-cases
- LinkedIn Marketing API terms: https://www.linkedin.com/legal/l/marketing-api-terms
- Nexscope post search: https://www.nexscope.ai/api-docs/social-linkedin-search-posts
- Nexscope post/comments: https://www.nexscope.ai/api-docs/social-linkedin-post
- Woodpecker collection API: https://developers.woodpecker.co/docs/linkedin/collecting-profiles/post-collect-profiles/
- Woodpecker collection overview: https://developers.woodpecker.co/docs/linkedin/overview/
- Bright Data LinkedIn collection: https://brightdata.com/solutions/data-collection/linkedin

## Remaining work â€” correct execution order

1. **Live data integration feasibility:** assessed above. No compliant end-to-end provider is currently approved; keep this blocked unless written provider evidence and user-authorised credentials become available. Do not claim live discovery is implemented.
2. **Live LinkedIn phrase-based post discovery:** not implemented; blocked on an approved data source/provider.
3. **Live commenter retrieval and all-commenter coverage:** not implemented; blocked on an approved source that documents complete retrieval and API access.
4. **Clean-environment installation and tests:** complete for the current pulled commit; rerun only if source code changes.
5. **Interactive deployment smoke test:** user-confirmed all five key app functions work. Exact Streamlit Cloud commit identity remains unverified; HTTP 200 and matching local/GitHub HEAD alone do not prove the deployed revision.
6. **Submission package audit:** documentation files are present and internally disclose the live-data limitation. Final consistency/content audit and repository metadata check remain.
7. Record the 5â€“10 minute demo **last**, after the remaining package checks. The recording must clearly identify synthetic/manual data and must not imply live LinkedIn retrieval.

## Honest completion statement

The Streamlit MVP, supplied-data processing workflow, embedding-based ranking, traceable CSV/JSON exports, provenance disclosures, upload-size validation, CSV formula sanitisation, automated tests and core documentation are implemented. The deployed demonstration uses synthetic test data. Live LinkedIn phrase-based discovery and live comment retrieval are not implemented. The provider review found no currently verified end-to-end integration that can be responsibly enabled for this prospecting/export use case. The project must not be represented as a fully automated live LinkedIn discovery system.

## Third-party provider assessment

See the Provider feasibility decision above and TECHNICAL_NOTE.md, section 11. No provider is currently approved or integrated.
