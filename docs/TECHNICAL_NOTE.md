# SchoolIntel Technical Note

## Architecture
Streamlit (`app.py`) loads supplied JSON through `JsonDataConnector`. The discovery service normalises five posts, deduplicates commenters by profile URL, retains post URL relationships, and invokes the ranking module. The export service emits one CSV row per commenter/post edge and nested JSON.

## Data approach
The MVP analyses supplied JSON only; it does not retrieve LinkedIn data. Empty commenter arrays are warned about. Commenter records without profile URLs are warned about in the UI and excluded because they cannot be deduplicated or linked. Optional missing fields remain blank. Source authenticity, authorisation and comment completeness are not independently verified.

## AI method and scoring
Model: `sentence-transformers/all-MiniLM-L6-v2`. The supplied profile context is embedded and compared with eight target persona descriptions: consultant, former principal, director, owner, trustee, edu-entrepreneur, multi-school professional and school decision-maker connection. The strongest persona similarity is selected. Supplied comment text is separately compared with the search phrase; if no comment text exists, profile context is used as a clearly documented proxy. Activity is the number of supplied posts commented on, normalised by the maximum in this dataset.

```python
raw_score = 0.70 * best_persona_similarity + 0.20 * comment_phrase_similarity + 0.10 * (commented_post_count / max_commented_post_count)
final_score = 100 * (raw_score - dataset_min) / (dataset_max - dataset_min)
```

Equal raw scores map to 0 for all profiles. Scores are relative estimates, not probabilities. Confidence bands are heuristic similarity thresholds, not calibrated confidence.

## Traceability and exports
Profiles are deduplicated by profile URL and retain all supplied post URLs. CSV contains one row per commenter/post pair. JSON nests linked commenters under each post and includes a separate ranked list. Missing source fields remain blank; no profile or evidence is fabricated.

## Limitations and production path
1. This tool analyses supplied JSON only; it does not search LinkedIn or retrieve comments.
2. Comment completeness is not verified.
3. Scores and persona classifications are estimates, not probabilities or verified credentials.
4. Production retrieval requires an official LinkedIn API where the exact intended use is permitted, or a licensed provider with documented authorisation, coverage, pagination, retention and export rights. No scraping, login automation, CAPTCHA bypass or access-control circumvention is included.

The bundled data is synthetic test data. The manual dataset is user-supplied and unverified, not scraped output.
