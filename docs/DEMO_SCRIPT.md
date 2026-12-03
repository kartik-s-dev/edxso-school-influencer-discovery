# 7-minute demo script

## Important demo rule

Keep the synthetic fixture and manually supplied dataset clearly separate. Never describe synthetic records as genuine LinkedIn activity. The current manually supplied dataset contains five posts, four commenter profiles with profile URLs and three unresolved records excluded from ranking.

1. **0:00?0:45 ? Introduction:** Explain the problem and six workflow stages. State clearly that the app does not scrape LinkedIn or automate login.
2. **0:45?1:30 ? Phrase input:** Enter `K12 B2B Sales` and show the data-source selector. Explain that the phrase is used for semantic ranking, not live LinkedIn search.
3. **1:30?2:15 ? Dataset selection:** Select the user-supplied JSON dataset. Show five supplied post records and explain that dates are approximate conversions from relative labels.
4. **2:15?3:00 ? Data integrity:** Show four unique commenter profiles with profile URLs. Explain deduplication by profile URL and source-post traceability. Expand the unresolved-record section and explain why those three records are excluded from ranking.
5. **3:00?4:30 ? AI analysis:** Show role, organisation, location, school-ecosystem indicator flags, embedding relevance score and explanation. Clarify that similarity scores are not probabilities, identity verification or buying intent.
6. **4:30?5:30 ? Exports:** Download CSV and JSON from the browser. Open both files and verify commenter-to-post traceability using `commented_on_posts`. Do not claim browser download verification until both files have been checked.
7. **5:30?7:00 ? Real-data path and limitations:** Explain that genuine live discovery and complete comment retrieval require an authorised API or compliant provider. Explain data permissions, completeness and profile-verification limitations.

## Optional synthetic-fixture demonstration

If demonstrating the synthetic fixture, explicitly label it as synthetic test data. Its `example.invalid` profile URLs are reserved placeholders and do not represent real people or LinkedIn activity.
