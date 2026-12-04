# LinkedIn School Influencer Discovery Tool

A local-first MVP for processing an authorised five-post dataset, extracting and deduplicating commenters, analysing professional context with sentence embeddings, ranking profiles, and exporting traceable CSV/JSON results.

## Important: data access and scope

This application does not scrape LinkedIn, automate login, bypass CAPTCHA, evade rate limits, or circumvent access controls.

The MVP accepts an included synthetic test dataset or a JSON dataset supplied by the user or an authorised provider.

Live LinkedIn post discovery and live commenter extraction are NOT implemented. A genuine run requires an authorised source dataset. The included fixture uses example.invalid URLs and is synthetic test data, not genuine LinkedIn activity.

## Requirements

- Python 3.13 (tested in the current development environment).
- Windows PowerShell.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

## Final-round requirement status

The current implementation is a supplied-data analysis MVP. It does not perform live LinkedIn phrase-based post discovery or retrieve comments from LinkedIn. The bundled synthetic fixture is for software testing only. The separate manually supplied dataset is incomplete and its source/authorisation are not independently verified. Therefore this version does not meet the additional final-round requirement to scrape and work with real LinkedIn data. Do not describe it as a live LinkedIn scraper or claim complete commenter extraction. A live connector remains blocked until an authorised provider/API and its permitted use, coverage, pagination, export rights and credentials are established.

## 1. Architecture

The MVP uses a local Streamlit application and a Python discovery module.

The application accepts a JSON dataset containing exactly five post records. The discovery module validates the records, deduplicates commenters by profile URL, retains the post references associated with each commenter, and performs semantic ranking.

No database, background worker or live LinkedIn scraping component is included.

## 2. Data access and retrieval approach

The required workflow involves phrase-based LinkedIn post discovery and comment retrieval. This implementation does not independently perform those operations.

The MVP uses the supplied-data approach:
- A clearly labelled synthetic fixture for testing.
- User-supplied JSON records.
- Records obtained from an authorised API or compliant provider.

A production provider connector has not been implemented because no provider credentials or approved API integration were supplied.

Any future connector must use the provider's documented API, permissions and contractual terms. The application must not bypass authentication, CAPTCHA, rate limits or access controls.

## 3. AI/ML method

The implementation uses `sentence-transformers/all-MiniLM-L6-v2`.

It encodes:
1. The user's search phrase.
2. The available professional-context text for each commenter, including name, role, organisation, location and bio.

The application calculates cosine similarity between the phrase embedding and each profile embedding. The similarity value is transformed into a 0–100 estimate for display. Profiles with no supplied professional-context text are retained for traceability but are not embedded or assigned a numeric score; their explanation states that evidence is insufficient.

This is semantic embedding-based ranking rather than exact keyword matching alone.

Profiles without professional-context text receive a null score and are placed after profiles with scorable evidence. The average relevance KPI excludes these unscored profiles. Available scores are similarity estimates, not probabilities, verified relevance labels, buying-intent predictions or endorsements. They must not be interpreted as calibrated confidence scores.

## 4. School-ecosystem indicators

The application identifies supplied text that may indicate:
- School leadership.
- Education advisory work.
- Education entrepreneurship.
- Relationships across multiple schools.

These indicators are evidence cues for human review. They are not proof of credentials, employment or professional relationships.

## 5. Deduplication and traceability

Commenters are deduplicated using their profile URL.

When the same profile appears on multiple supplied posts, the result retains the associated post references. This allows a reviewer to trace a ranked commenter back to the supplied source posts.

The exported results include available post and profile information, indicator evidence, similarity scores and explanations.

## 6. Validation and testing

The ingestion module validates the supplied records before analysis. The automated tests cover:
- Five-post validation.
- Commenter deduplication.
- Post-to-commenter traceability.
- Newest-first post ordering.
- Missing profile URLs.
- Duplicate post URLs.
- Malformed commenter arrays.
- Invalid dates and URLs.
- Blank search phrases.
- Empty commenter results.
- Semantic score labelling.
- Invalid embedding output.

Tests use a deterministic injected encoder so that unit tests do not require downloading the production model.

## 7. Exports

The application provides CSV and JSON downloads from the current analysis session.

The exports preserve the relationship between commenters and the supplied posts. The source label distinguishes synthetic test data from user-supplied data.

## 8. Limitations and responsible handling

The bundled dataset is synthetic and uses reserved `.invalid` URLs. It is not genuine LinkedIn output.

The application cannot independently verify:
- The identity of a commenter.
- Current employment or organisation.
- School-related credentials or relationships.
- Whether the supplied posts are the five most recent.
- Whether all comments have been supplied.

User-supplied data authorisation and completeness are not independently verified.

Collect only the minimum necessary personal data. Establish appropriate purpose, lawful basis, notice/consent where required, access restrictions and retention/deletion rules before production use.

No persistent application database is included in this MVP.

## 9. Setup

See the root README for Windows PowerShell setup instructions.

The current development environment uses Python 3.13.5. The embedding model is downloaded on first inference unless it is already cached locally.

## 10. Current user-supplied dataset and integrity notes

The current manually supplied dataset contains five LinkedIn post records and four unique commenter profiles with profile URLs.

Three unresolved records are documented separately and excluded from structured profile ranking because profile URLs were missing or the exact source-post mapping could not be established. They must not be treated as verified commenter profiles.

The supplied post dates are approximate conversions from LinkedIn relative date labels observed on 2026-12-03. They are not independently verified exact publication dates.

The collected comments represent visible information supplied for this MVP. The completeness of the comment lists has not been established. Therefore, the four ranked profiles must not be described as all commenters on the five posts.

The input `collection_notes` metadata records the source, date qualification, completeness statement and excluded records. JSON export preserves this metadata for review and traceability.

The current dataset is user-supplied manual data. It is not the result of automated LinkedIn discovery or scraping. The application does not independently verify the authenticity or authorisation of supplied records.

## 11. Third-party provider assessment (2026-12-04)

A preliminary documentation review was performed before selecting any LinkedIn data provider. No provider has been approved or integrated.

### Nexscope

Its published LinkedIn Search Posts operation searches public posts by keyword using Google Search indexing and then retrieves public LinkedIn pages. The documentation explicitly describes results as best-effort rather than complete LinkedIn-native search. Comment data is limited to LinkedIn's public preview; comment pagination and a complete comment list are not available. This does not satisfy the assignment's requirement to identify all commenters on the selected posts.

References:
- https://learn.nexscope.ai/social/
- https://www.nexscope.ai/api-docs/social-linkedin-post

### Woodpecker

Its documented API accepts up to 100 already-known LinkedIn post URLs and can asynchronously collect profiles and comment text from comments and/or reactions. It does not document phrase-based post discovery. Its documentation also says collected lists are available in the Woodpecker application and are not exposed as a separate public API resource. This may help with a manually sourced post URL workflow, but it is not an end-to-end provider connector for the assignment.

References:
- https://developers.woodpecker.co/docs/linkedin/overview/
- https://developers.woodpecker.co/docs/linkedin/collecting-profiles/post-collect-profiles/

### Bright Data

Its LinkedIn collection page advertises proxy rotation and CAPTCHA/anti-bot bypass. This project will not implement or recommend a workflow that relies on bypassing platform access controls or anti-bot protections. A vendor's statement that data is public or compliant is not, by itself, independent proof that a particular use is authorised.

Reference:
- https://brightdata.com/solutions/data-collection/linkedin

### Selection decision

No third-party connector will be added until the provider supplies written answers and contractual evidence covering:
- lawful and authorised source/collection method for the exact LinkedIn data;
- permission to process, retain and export post, comment and profile data for this assignment's purpose;
- keyword-based discovery of five recent posts;
- coverage and pagination for all commenters on each post;
- profile URLs and post-to-comment traceability;
- retention, deletion, privacy and geographic processing terms;
- API access, pricing, rate limits and data completeness guarantees/limitations.

LinkedIn's own API terms and restricted-use guidance must also be checked for the intended use. Official LinkedIn member data is restricted from sales/prospecting use cases and may not be exported or transferred as a prospect list. The project's school-influencer discovery use case must not assume official API approval or permitted use without written confirmation.

References:
- https://learn.microsoft.com/en-us/linkedin/marketing/restricted-use-cases
- https://developer.linkedin.com/legal

### Current implementation decision

Continue with the existing authorised/user-supplied JSON ingestion workflow and clearly labelled synthetic fixture. Do not add scraping, login automation, CAPTCHA or anti-bot bypass, or an unverified third-party data feed. This preserves the working MVP while keeping the live-data limitation explicit.
