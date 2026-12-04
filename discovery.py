from __future__ import annotations

import os
from datetime import date, datetime, timezone
from typing import Any
from urllib.parse import urlsplit

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)


def _clean(value: Any) -> str:
    """Convert optional input values to safe, trimmed strings."""
    if value is None:
        return ""
    return str(value).strip()


def _validate_url(value: str, field: str) -> None:
    """Require an absolute HTTP(S) URL. Reserved .invalid URLs remain valid for tests."""
    try:
        parsed = urlsplit(value)
        valid = (
            parsed.scheme in ("http", "https")
            and bool(parsed.netloc)
            and bool(parsed.hostname)
        )
    except ValueError:
        valid = False

    if not valid:
        raise ValueError(f"{field} must be a valid absolute HTTP(S) URL")


def _parse_date(value: str) -> datetime:
    """Parse ISO-8601 date or datetime values into comparable UTC datetimes."""
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        try:
            parsed_date = date.fromisoformat(value)
            parsed = datetime.combine(parsed_date, datetime.min.time())
        except ValueError as exc:
            raise ValueError(
                f"Invalid date '{value}'. Use ISO-8601 YYYY-MM-DD or datetime."
            ) from exc

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    return parsed.astimezone(timezone.utc)


def load_records(raw: dict[str, Any]):
    """Normalise nested-input and exported-result JSON formats."""
    if not isinstance(raw, dict) or not isinstance(raw.get("posts"), list):
        raise ValueError("Expected an object containing a 'posts' array")

    posts = []
    by_url = {}
    commenters: dict[str, dict[str, Any]] = {}

    def add_commenter(c, post_urls):
        if not isinstance(c, dict):
            raise ValueError("Each commenter must be an object")

        profile = _clean(c.get("profile_url"))
        if not profile:
            raise ValueError("Every commenter requires profile_url")
        _validate_url(profile, "Commenter profile_url")

        if not isinstance(post_urls, list) or not post_urls:
            raise ValueError(
                f"Commenter {profile} must be linked to at least one supplied post"
            )

        for linked_url in post_urls:
            if linked_url not in by_url:
                raise ValueError(
                    f"Commenter {profile} references an unknown post: {linked_url}"
                )

        item = commenters.setdefault(
            profile,
            {
                "name": "",
                "profile_url": profile,
                "role": "",
                "organisation": "",
                "location": "",
                "bio": "",
                "commented_on": [],
            },
        )

        field_map = {
            "name": ("name",),
            "role": ("role", "current_role"),
            "organisation": ("organisation",),
            "location": ("location",),
            "bio": ("bio", "school_ecosystem_indicators"),
        }

        for target, candidates in field_map.items():
            for candidate in candidates:
                value = _clean(c.get(candidate))
                if value and not item[target]:
                    item[target] = value
                    break

        for linked_url in post_urls:
            if linked_url not in item["commented_on"]:
                item["commented_on"].append(linked_url)

    for index, p in enumerate(raw["posts"], start=1):
        if not isinstance(p, dict):
            raise ValueError(f"Post {index} must be an object")

        url = _clean(p.get("post_url"))
        if not url:
            raise ValueError(f"Post {index} requires post_url")
        _validate_url(url, f"Post {index} post_url")

        if url in by_url:
            raise ValueError(f"Duplicate post_url supplied: {url}")

        author = _clean(p.get("author"))
        post_date = _clean(p.get("date"))
        snippet = _clean(p.get("snippet"))

        if not author or not post_date or not snippet:
            raise ValueError(
                f"Post {index} requires author, date and snippet"
            )

        _parse_date(post_date)

        post = {
            "post_url": url,
            "author": author,
            "date": post_date,
            "snippet": snippet,
        }
        by_url[url] = post
        posts.append(post)

        raw_commenters = p.get("commenters", [])
        if not isinstance(raw_commenters, list):
            raise ValueError(f"Post {index} commenters must be an array")

        for commenter_index, c in enumerate(raw_commenters, start=1):
            add_commenter(c, [url])

    # Also support the application's exported JSON format.
    exported_commenters = raw.get("commenters", [])
    if not isinstance(exported_commenters, list):
        raise ValueError("Top-level commenters must be an array")

    for c in exported_commenters:
        if not isinstance(c, dict):
            raise ValueError("Each top-level commenter must be an object")

        raw_links = c.get("commented_on_posts", [])
        if isinstance(raw_links, str):
            linked_urls = [
                link.strip() for link in raw_links.split(";") if link.strip()
            ]
        elif isinstance(raw_links, list):
            linked_urls = [_clean(link) for link in raw_links if _clean(link)]
        else:
            raise ValueError("commented_on_posts must be a string or array")

        add_commenter(c, linked_urls)

    ordered_posts = sorted(
        posts,
        key=lambda item: _parse_date(item["date"]),
        reverse=True,
    )

    return ordered_posts, list(commenters.values())

def validate_records(posts, commenters):
    """Validate the normalised assignment input."""
    if not isinstance(posts, list):
        raise ValueError("Posts must be a list")
    if not isinstance(commenters, list):
        raise ValueError("Commenters must be a list")

    if len(posts) != 5:
        raise ValueError(
            f"Expected exactly 5 post records for the assignment workflow; received {len(posts)}"
        )

    for post in posts:
        if not isinstance(post, dict):
            raise ValueError("Each post must be an object")
        for field in ("post_url", "author", "date", "snippet"):
            if not _clean(post.get(field)):
                raise ValueError(f"Each post requires {field}")
        _validate_url(_clean(post["post_url"]), "post_url")
        _parse_date(_clean(post["date"]))

    for commenter in commenters:
        if not isinstance(commenter, dict) or not _clean(
            commenter.get("profile_url")
        ):
            raise ValueError("A commenter is missing profile_url")
        _validate_url(
            _clean(commenter["profile_url"]),
            "Commenter profile_url",
        )


def _profile_text(c):
    return " ".join(
        [
            _clean(c.get("name")),
            _clean(c.get("role")),
            _clean(c.get("organisation")),
            _clean(c.get("location")),
            _clean(c.get("bio")),
        ]
    ).strip()


def _indicators(text):
    low = text.lower()

    groups = {
        "School leadership": [
            "principal", "school director", "school owner",
            "trustee", "head of school",
        ],
        "Education advisory": [
            "education consultant", "school consultant",
        ],
        "Education entrepreneurship": [
            "edtech", "education entrepreneur", "education startup",
            "school startup", "education technology",
        ],
        "Multi-school relationships": [
            "school network", "multiple schools",
            "schools group", "school chain",
        ],
    }

    return [
        label
        for label, terms in groups.items()
        if any(term in low for term in terms)
    ]


def _profile_category(indicator_text):
    """Return a conservative UI category based only on explicit school indicators."""
    indicators = {item.strip() for item in _clean(indicator_text).split(";") if item.strip()}
    for label in ("School leadership", "Education advisory", "Education entrepreneurship", "Multi-school relationships"):
        if label in indicators:
            return label
    return "Other / unclassified"


def analyse_and_rank(phrase, posts, commenters, encoder=None):
    """Rank supplied commenter profiles using sentence-embedding similarity."""
    phrase = _clean(phrase)
    if not phrase:
        raise ValueError("Search phrase cannot be empty")

    validate_records(posts, commenters)

    post_rows = [
        {
            **post,
            "commenter_count": sum(
                post["post_url"] in commenter["commented_on"]
                for commenter in commenters
            ),
        }
        for post in posts
    ]

    if not commenters:
        return [], post_rows

    if encoder is None:
        try:
            from sentence_transformers import SentenceTransformer
            encoder = SentenceTransformer(MODEL_NAME)
        except Exception as exc:
            raise RuntimeError(
                f"Could not load embedding model '{MODEL_NAME}': {exc}"
            ) from exc

    profile_texts = [_profile_text(c) for c in commenters]
    scored_indices = [
        index for index, profile_text in enumerate(profile_texts)
        if profile_text
    ]

    similarities_by_index = {}
    if scored_indices:
        descriptions = [
            phrase,
            *[profile_texts[index] for index in scored_indices],
        ]
        try:
            vectors = np.asarray(
                encoder.encode(descriptions, normalize_embeddings=True),
                dtype=float,
            )
        except Exception as exc:
            raise RuntimeError(f"Embedding generation failed: {exc}") from exc

        if (
            vectors.ndim != 2
            or vectors.shape[0] != len(descriptions)
            or vectors.shape[1] == 0
            or not np.isfinite(vectors).all()
        ):
            raise ValueError("Embedding model returned invalid vectors")

        similarities = cosine_similarity(vectors[0:1], vectors[1:])[0]
        similarities_by_index = {
            index: float(similarity)
            for index, similarity in zip(scored_indices, similarities)
        }

    ranked = []

    for index, commenter in enumerate(commenters):
        text = profile_texts[index]
        indicators = _indicators(text)
        similarity = similarities_by_index.get(index)

        if similarity is None:
            score = None
            explanation = (
                "Insufficient professional information was supplied to "
                "estimate semantic relevance. This profile is retained for "
                "traceability and placed after profiles with scorable evidence."
            )
        else:
            # This is a clipped cosine-similarity estimate, not a probability.
            score = round(float(np.clip(similarity, 0, 1)) * 100, 1)
            explanation = (
                f"Semantic similarity estimate: {score}/100 "
                f"(clipped cosine similarity; not a probability). "
            )
            if indicators:
                explanation += (
                    "Supplied professional text indicates: "
                    + ", ".join(indicators)
                    + ". These indicators are evidence cues, not verified credentials."
                )
            else:
                explanation += (
                    "No explicit school-ecosystem indicator was identified "
                    "in the supplied profile text."
                )

        ranked.append(
            {
                "name": commenter.get("name", ""),
                "profile_url": commenter["profile_url"],
                "current_role": commenter.get("role", ""),
                "organisation": commenter.get("organisation", ""),
                "location": commenter.get("location", ""),
                "school_ecosystem_indicators": "; ".join(indicators),
                "relevance_score": score,
                "semantic_similarity_score": score,
                "explanation": explanation,
                "commented_on_posts": "; ".join(commenter["commented_on"]),
            }
        )

    ranked.sort(
        key=lambda item: (
            item["semantic_similarity_score"] is None,
            -(item["semantic_similarity_score"] or 0),
        )
    )

    return ranked, post_rows


def export_rows(ranked):
    return [
        {
            key: value
            for key, value in item.items()
            if not key.startswith("_")
        }
        for item in ranked
    ]
