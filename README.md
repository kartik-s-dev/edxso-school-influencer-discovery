# LinkedIn School Influencer Discovery Tool

A compact, local-first MVP for the supplied-data stages of the six-stage workflow: phrase input, five-post dataset ingestion, commenter deduplication, embedding-based professional-context analysis, ranking/explanations, and CSV/JSON export.

## Final-round data requirement — important

The final-round instruction asks for real LinkedIn data. This repository does **not** implement live LinkedIn post discovery or live comment retrieval. The app analyses supplied JSON only. The synthetic fixture is for software testing and must not be presented as real data. Do not claim the current MVP satisfies the real-data collection requirement.

## Data access — important

This project **does not scrape LinkedIn** and does not automate login, bypass CAPTCHA, evade rate limits, or circumvent access controls. LinkedIn does not provide the public phrase-based post-search/comment-retrieval API described in the assignment. The MVP therefore accepts JSON uploaded by a user. Uploading a file does not independently establish that its source, authenticity, permissions or completeness are verified. The included five-post fixture is explicitly synthetic; its `example.invalid` URLs are non-working placeholders, not fabricated real profiles. The current manually supplied dataset contains five posts and four unique commenter profiles with profile URLs. Three unresolved records are documented separately and excluded from AI ranking. A genuine five-post run requires an authorised source dataset.

## Quick start (Windows PowerShell)

```powershell
cd path\to\edxso-school-influencer-discovery
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). First model use downloads `sentence-transformers/all-MiniLM-L6-v2`; set `EMBEDDING_MODEL` to a locally cached compatible sentence-transformers model if needed.

## Use real authorised records

Choose **Upload JSON dataset** and upload a file matching [`docs/DATA_SCHEMA.md`](docs/DATA_SCHEMA.md). Exactly five post records are required. Profile URLs are deduplicated; source post URLs are retained per commenter. Missing role, organisation, location or bio fields remain blank.

## AI ranking

The app encodes the search phrase and each available professional profile description with Sentence Transformers (`all-MiniLM-L6-v2`) and ranks by cosine similarity. Profiles with no professional-context text are retained for traceability but receive no numeric score and appear after scorable profiles. The average relevance KPI excludes unscored profiles. School-ecosystem indicator flags (leadership, advisory, entrepreneurship, multi-school relationships) are shown separately as transparent evidence cues; they do not replace semantic ranking. Explanations expose the similarity estimate and any detected indicators. Scores are not probabilities, identity verification or claims of buying intent.

## Architecture

- `app.py`: Streamlit UI and CSV/JSON download.
- `discovery.py`: ingestion, validation, profile deduplication, traceability, embeddings and ranking.
- `data/sample_dataset.json`: labelled synthetic fixture only.
- `tests/`: automated tests using a deterministic test encoder; production inference uses Sentence Transformers.
- `docs/DATA_SCHEMA.md`: provider/manual input contract.
- `docs/TECHNICAL_NOTE.md`: architecture, method, access constraints and limitations.
- `docs/DEMO_SCRIPT.md`: 5–10 minute demo walkthrough.

## Privacy and production notes

Store only fields needed for the outreach purpose. Establish lawful basis, consent/notice, access controls, retention/deletion schedule and provider contractual permissions before production use. The local MVP does not persist uploaded datasets to an application database. For production phrase discovery, connect only an official permitted API or licensed compliant provider using its documented terms and credentials.

## Current limitations

- No LinkedIn provider/API credentials were supplied; genuine live post discovery and complete live commenter extraction are therefore not enabled.
- The app validates five supplied posts but cannot independently establish that they are the five most recent or that the supplied commenter lists are complete.
- The sample fixture is not evidence of real LinkedIn data or live-source accuracy.
- The embedding model must be downloaded once or made available locally. The tested environment uses Python 3.13.5.
