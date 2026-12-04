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

Commenter: `profile_url` (needed for deduplication/linking); optional `name`, `role`, `organisation`, `location`, `bio`, `comment_text`. Missing optional fields remain blank. Missing profile URLs are warned about and excluded. Same profile URLs are deduplicated while retaining all associated post URLs. See [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md).

## Ranking formula

Model: `sentence-transformers/all-MiniLM-L6-v2`. Each supplied profile context (headline/name, role, organisation, location, bio and comment text) is embedded and compared against eight target personas: consultant, former principal, director, owner, trustee, edu-entrepreneur, multi-school professional and school decision-maker connection. The best persona similarity is used. Comment text is separately compared with the search phrase where supplied; otherwise profile context is the documented fallback. Activity is the number of supplied posts commented on, normalised by the dataset maximum.

```python
raw_score = (
    0.70 * best_persona_similarity
    + 0.20 * comment_phrase_similarity
    + 0.10 * (commented_post_count / max_commented_post_count)
)
final_score = 100 * (raw_score - dataset_min) / (dataset_max - dataset_min)
```

Equal raw scores map to 0.0 for every profile. Displayed scores are relative estimates, not probabilities. They depend on the supplied dataset. Persona confidence bands are heuristic similarity bands, not calibrated probabilities or verified credentials.

## Exports

CSV contains one row per commenter/post pair with columns: `post_url, post_author, post_date, commenter_name, commenter_url, role, organisation, location, persona, score, rank, explanation`. JSON contains nested posts with linked commenters and a separately sorted `ranked_commenters` array. CSV values are spreadsheet-formula sanitised.

## Architecture

- `app.py`: Streamlit UI, warnings, ranked table, profile detail, post list, exports.
- `connectors/json_connector.py`: JSON parsing and validation.
- `discovery.py`: deduplication, persona embeddings, scoring and explanations.
- `services/discovery_service.py`: orchestration.
- `services/export_service.py`: linked CSV/JSON exports.
- `tests/`: deterministic unit tests.

## Limitations

1. Analyses supplied data only; does not search LinkedIn or discover posts.
2. Comment completeness is not verified. Empty posts and missing commenter URLs are warned about; un-linkable records are excluded.
3. Scores and persona classifications are estimates, not probabilities or proof of credentials, role or decision-making authority.
4. Compliant production retrieval requires an official LinkedIn API where the intended use is permitted, or a licensed data provider with documented rights, coverage, pagination, retention and export permissions. No login automation, scraping, CAPTCHA bypass, rate-limit evasion or access-control circumvention.

The included fixture is synthetic and uses reserved `.invalid` URLs. It is development-only and is not real LinkedIn data.
