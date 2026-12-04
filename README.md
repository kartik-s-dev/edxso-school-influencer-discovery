# SchoolIntel — LinkedIn School Influencer Discovery Tool

A Streamlit MVP that analyses five **supplied** post records and their supplied commenters, deduplicates profiles by profile URL, compares professional evidence with school-network target personas, ranks the supplied profiles and exports traceable results.

> **Data access notice:** This tool analyses supplied JSON only. It does not search LinkedIn, scrape posts, retrieve comments live or automate LinkedIn login. Comment completeness and source authorisation are not independently verified. Synthetic records are development-only and must never be presented as real LinkedIn data.

## Setup (Windows PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
streamlit run app.py
```

Open the local URL printed by Streamlit. First inference may download `sentence-transformers/all-MiniLM-L6-v2`. Set `EMBEDDING_MODEL` to another compatible local Sentence Transformers model if needed.

## Input JSON schema

Root object: `posts` array containing exactly five post records; optional `collection_notes` metadata.

Post: `post_url`, `author`, `date` (ISO-8601), `snippet` (required); `commenters` array (optional, may be empty).

Commenter: `profile_url` is optional; optional fields include `name`, `headline`, `role`, `organisation`, `location`, `bio`, `comment_text`. Blank profile URLs are retained per post in nested JSON and CSV, never merged or ranked, and shown in a separate UI table. Valid profile URLs are deduplicated while retaining post traceability. Posts may include `collection_note`. See [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md).

## Ranking formula

Model: `sentence-transformers/all-MiniLM-L6-v2`. Each supplied profile context (headline/name, role, organisation, location, bio and comment text) is embedded and compared against eight target personas: consultant, former principal, director, owner, trustee, edu-entrepreneur, multi-school professional and school decision-maker connection. The best persona similarity is used. Comment text is separately compared with the search phrase where supplied; otherwise profile context is the documented fallback. Activity is the number of supplied posts commented on, normalised by the dataset maximum.

```python
raw_score = (
    clip((best_persona_similarity - 0.10) / 0.50, 0, 1) * 90
    + min(10, 10 * activity_norm) if best_persona_similarity >= 0.22
)
final_score = raw_score  # for fewer than 30 profiles
```

Equal raw scores map to 0.0 for every profile. Displayed scores are relative estimates, not probabilities. They depend on the supplied dataset. Persona confidence bands are heuristic similarity bands, not calibrated probabilities or verified credentials.

## Exports

CSV contains one row per commenter/post pair with columns: `post_url, post_author, post_date, commenter_name, commenter_url, role, organisation, location, persona, confidence, score, rank, explanation`. JSON contains nested posts with linked commenters and a separately sorted `ranked_commenters` array. CSV values are spreadsheet-formula sanitised.

## Architecture

- `app.py`: Streamlit UI, warnings, ranked table, profile detail, post list, exports.
- `connectors/json_connector.py`: JSON parsing and validation.
- `discovery.py`: deduplication, persona embeddings, scoring and explanations.
- `services/discovery_service.py`: orchestration.
- `services/export_service.py`: linked CSV/JSON exports.
- `tests/`: deterministic unit tests.

## Limitations

1. Analyses supplied data only; does not search LinkedIn or discover posts.
2. Comment completeness is not verified; collection_note is shown as information when supplied. Empty posts without a collection_note are warned about; blank-profile commenters are retained but unranked and never deduplicated.
3. Scores and persona classifications are estimates, not probabilities or proof of credentials, role or decision-making authority.
4. Compliant production retrieval requires an official LinkedIn API where the intended use is permitted, or a licensed data provider with documented rights, coverage, pagination, retention and export permissions. No login automation, scraping, CAPTCHA bypass, rate-limit evasion or access-control circumvention.

The included fixture is synthetic and uses reserved `.invalid` URLs. It is development-only and is not real LinkedIn data.
