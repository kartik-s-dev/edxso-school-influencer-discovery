from __future__ import annotations

import pandas as pd

CSV_COLUMNS = [
    "post_url", "post_author", "post_date", "commenter_name", "commenter_url",
    "role", "organisation", "location", "persona", "score", "rank", "explanation",
]


def sanitise_csv_value(value):
    if not isinstance(value, str):
        return value
    probe = value.lstrip(" \\t\\r\\n\\v\\f")
    return "'" + value if probe.startswith(("=", "+", "-", "@")) else value


def sanitise_csv_dataframe(frame: pd.DataFrame) -> pd.DataFrame:
    safe = frame.copy()
    for column in safe.columns:
        safe[column] = safe[column].map(sanitise_csv_value)
    return safe


def build_linked_exports(posts, ranked):
    """Return one CSV row per commenter/post edge and nested post JSON."""
    by_url = {row["profile_url"]: row for row in ranked}
    rows, nested_posts = [], []
    for post in posts:
        linked = []
        for person in ranked:
            if post["post_url"] not in person.get("commented_on_posts", []):
                continue
            linked.append(person)
            rows.append({
                "post_url": post.get("post_url", ""),
                "post_author": post.get("author", ""),
                "post_date": post.get("date", ""),
                "commenter_name": person.get("name", ""),
                "commenter_url": person.get("profile_url", ""),
                "role": person.get("current_role", ""),
                "organisation": person.get("organisation", ""),
                "location": person.get("location", ""),
                "persona": person.get("persona", ""),
                "score": person.get("relevance_score", ""),
                "rank": person.get("rank", ""),
                "explanation": person.get("explanation", ""),
            })
        nested_posts.append({
            **post,
            "commenters": [{
                "name": p.get("name", ""), "profile_url": p.get("profile_url", ""),
                "role": p.get("current_role", ""), "organisation": p.get("organisation", ""),
                "location": p.get("location", ""), "persona": p.get("persona", ""),
                "score": p.get("relevance_score", ""), "rank": p.get("rank", ""),
                "explanation": p.get("explanation", ""),
            } for p in linked],
        })
    return pd.DataFrame(rows, columns=CSV_COLUMNS), nested_posts


def build_ranked_json(phrase, source, posts, ranked, collection_notes):
    _, nested_posts = build_linked_exports(posts, ranked)
    return {
        "phrase": phrase, "source": source, "posts": nested_posts,
        "ranked_commenters": ranked, "collection_notes": collection_notes,
    }
