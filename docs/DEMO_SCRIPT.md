# 7-minute software MVP demo script

## Final-round warning

The final-round instruction requires real LinkedIn data. The current application does not perform live LinkedIn post discovery or comment retrieval. The demo below demonstrates the supplied-data processing MVP only; it does not satisfy or prove the new real-data collection requirement. Do not submit a synthetic-data recording as evidence of real LinkedIn collection. Record a final-round demo only after an authorised real-data workflow is available and tested.

## Important demo rule

Keep the deployed synthetic fixture and any separately supplied manual dataset clearly separate. Never describe synthetic records as genuine LinkedIn activity. The deployed fixture contains five fictional posts and five fictional commenter profiles. A separate manually supplied dataset contains five post records, four commenter profiles with profile URLs and three unresolved records excluded from structured ranking; its dates are approximate and commenter coverage is not confirmed complete.

## Software workflow demonstration only: synthetic fixture (not final-round evidence)

1. **0:00–0:45 — Introduction:** Explain the problem and six workflow stages. State clearly that the app does not scrape LinkedIn or automate login.
2. **0:45–1:30 — Phrase input:** Show `K12 B2B Sales`. Explain that the phrase is used to semantically rank supplied professional-context records; it does not trigger live LinkedIn search.
3. **1:30–2:15 — Dataset provenance:** Select the included synthetic test dataset. Point out the synthetic status and the expanded provenance/limitations section. Explain that `example.invalid` URLs and fixture dates are fictional placeholders.
4. **2:15–3:00 — Supplied posts and commenters:** Run discovery and show the five supplied fixture posts and five fixture commenters. Explain deduplication by profile URL and post-to-commenter traceability. Do not imply these are real LinkedIn posts or people.
5. **3:00–4:30 — AI analysis and ranking:** Show role, organisation, location, school-ecosystem indicator flags, embedding relevance score and explanation. Clarify that similarity scores are not probabilities, identity verification or buying intent.
6. **4:30–5:30 — Exports:** Download CSV and JSON. The deployed synthetic-fixture CSV and JSON downloads have been inspected. Point out the post-to-commenter traceability fields and the JSON collection notes.
7. **5:30–7:00 — Responsible access and production path:** Explain that live phrase-based discovery and complete comment retrieval are not implemented. Production use requires a permitted official API or compliant licensed provider. Explain data permissions, source completeness, identity/profile verification and retention/consent limitations.

## Optional demonstration: separately supplied manual dataset

Only show this if the exact JSON file is available and has been checked before the demo. Explain that it contains five manually supplied post records and four unique commenter profiles with profile URLs. Three unresolved records are excluded from structured ranking. Dates are approximate conversions from relative LinkedIn labels observed on 2026-12-03, and the visible comments are not confirmed to be complete. Do not claim this dataset proves discovery of the five most recent posts or captures every commenter.

## Claims to avoid

- Do not say the app searches LinkedIn live.
- Do not call synthetic fixture records real LinkedIn activity.
- Do not describe the four manually ranked profiles as all commenters.
- Do not claim exact publication dates or independently verified identities.
- Do not describe similarity scores as probabilities or buying-intent predictions.
