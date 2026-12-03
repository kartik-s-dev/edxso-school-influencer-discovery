# Input JSON schema

The input JSON contains exactly five post objects in the posts array.

## Top-level fields
- dataset_type: Optional source label, e.g. USER_SUPPLIED_MANUAL_DATA.
- collection_notes: Optional metadata containing source, date_note, completeness and excluded_records.
- posts: Required array of exactly five post objects.

## Post fields
Required: post_url, author, date, snippet.
Optional: commenters.

## Commenter fields
Required: profile_url.
Optional: name, role, organisation, location, bio.

Commenters are deduplicated by profile_url. Source post URLs are retained and exported as commented_on_posts.

## Data integrity
Do not guess missing fields. Use only authorised or permitted data.
The sample_dataset.json fixture is synthetic and uses reserved example.invalid URLs. It is not genuine LinkedIn data.
