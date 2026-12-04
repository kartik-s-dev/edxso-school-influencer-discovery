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
similarity_score = clip(
    (best_persona_similarity - 0.10) / (0.60 - 0.10),
    0,
    1,
) * 100

activity_bonus = (
    min(10, 10 * activity_norm)
    if best_persona_similarity > 0.22
    else 0
)
raw_score = min(100, similarity_score + activity_bonus)

final_score = minmax(raw_scores) if profile_count >= 30 else raw_score
```

For fewer than 30 rankable profiles, scores use this fixed, dataset-independent similarity scale; they are not min-max normalised. At 30 or more profiles, min-max scaling is enabled. A matched persona receives a 0.1 display floor after min-max scaling so a genuine match is never shown as 0.0. The activity bonus is capped at 10 points and is applied only when similarity is strictly above the 0.22 match threshold.

Persona threshold: best persona similarity below 0.22 means persona `none`, confidence `low`, with the explanation: “Low match: no clear education link found in headline or comment.”

Confidence: `high` requires both strong similarity (at least 0.48) and an education cue in the headline or comment; `medium` means exactly one condition is present; `low` means neither is present (and all below-threshold matches are low).

Vendor guardrail: BPO, EdTech, vendor/service-provider and marketing profiles receive a maximum relevance score of 40 (after dataset scaling). They are not treated as school governance or ownership evidence and are never labelled principal, director, owner or trustee. Where school/education evidence exists they may be labelled `multi-school professional`; otherwise they are `none`. Vendor explanations quote supplied evidence and explicitly mark the profile as lower priority.

Headline parsing: if structured role or organisation fields are blank, the tool extracts a role from the first supplied headline segment and an organisation only from an explicit `at`/`@` phrase or comma-delimited company suffix. It does not complete truncated text or infer an organisation from an industry label.

Confidence: three independent evidence checks are used — target-persona similarity strictly above 0.22 (vendor/service-provider profiles do not count as target-persona matches), an education cue in the headline/comment, and a supplied or headline-parsed role/organisation. `high` requires all three; `medium` means one or two; `low` means none. Missing both role and organisation prevents a high-confidence label.

Displayed scores and persona labels are heuristic estimates, not probabilities or verified credentials.```

Equal raw scores map to 0.0 for every profile. Displayed scores are relative estimates, not probabilities. They depend on the supplied dataset. Persona confidence bands are heuristic similarity bands, not calibrated probabilities or verified credentials.

## Exports

CSV contains one row per commenter/post pair with columns: `post_url, post_author, post_date, commenter_name, commenter_url, role, organisation, location, persona, confidence, score, rank, explanation`. JSON contains nested posts with linked commenters and a separately sorted `ranked_commenters` array. CSV values are spreadsheet-formula sanitised.

## Architecture

- `app.py`: Streamlit UI, bundled user-supplied manual dataset selector, warnings, ranked table, profile detail, post list, exports.
- `connectors/json_connector.py`: JSON parsing and validation.
- `discovery.py`: deduplication, persona embeddings, scoring and explanations.
- `services/discovery_service.py`: orchestration.
- `services/export_service.py`: linked CSV/JSON exports.
- `tests/`: deterministic unit tests.

## Limitations

1. Analyses supplied data only; does not search LinkedIn or discover posts.
2. Comment completeness is not verified; collection_note is shown as information when supplied. The bundled manual dataset records the two supplied visible Post 2 commenters. Blank-profile commenters are retained in the unranked table and exports, and are never deduplicated.
3. Scores and persona classifications are estimates, not probabilities or proof of credentials, role or decision-making authority.
4. Compliant production retrieval requires an official LinkedIn API where the intended use is permitted, or a licensed data provider with documented rights, coverage, pagination, retention and export permissions. No login automation, scraping, CAPTCHA bypass, rate-limit evasion or access-control circumvention.

The included fixture is synthetic and uses reserved `.invalid` URLs. It is development-only and is not real LinkedIn data.
