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

The application calculates cosine similarity between the phrase embedding and each profile embedding. The similarity value is transformed into a 0–100 estimate for display.

This is semantic embedding-based ranking rather than exact keyword matching alone.

The score is a similarity estimate, not a probability, verified relevance label, buying-intent prediction or endorsement. It must not be interpreted as a calibrated confidence score.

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
