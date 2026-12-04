import json
from pathlib import Path
import numpy as np
import pytest
from discovery import load_records, validate_records, analyse_and_rank, _indicators

DATA = Path(__file__).parents[1] / "data" / "sample_dataset.json"

class TinyEncoder:
    def encode(self, texts, normalize_embeddings=True):
        # Deterministic stand-in for unit tests; production uses SentenceTransformer.
        return np.array([[1., 0.]] + [[1., 0.] if "principal" in t.lower() or "trustee" in t.lower() else [0., 1.] for t in texts[1:]])

def dataset():
    return json.loads(DATA.read_text(encoding="utf-8"))

def test_five_posts_and_dedup_traceability():
    posts, people = load_records(dataset())
    validate_records(posts, people)
    assert len(posts) == 5
    assert len(people) == 5
    p1 = next(x for x in people if x["profile_url"].endswith("test-profile-01"))
    assert len(p1["commented_on"]) == 2

def test_embedding_ranking_and_explanations():
    posts, people = load_records(dataset())
    ranked, post_rows = analyse_and_rank("K12 B2B Sales", posts, people, encoder=TinyEncoder())
    assert len(ranked) == 5
    assert ranked[0]["relevance_score"] >= ranked[-1]["relevance_score"]
    assert "Matches" in ranked[0]["explanation"] or "Low match" in ranked[0]["explanation"]
    assert len(post_rows) == 5

def test_rejects_not_five_posts():
    posts, people = load_records(dataset())
    with pytest.raises(ValueError, match="exactly 5"):
        validate_records(posts[:4], people)


def test_commenter_dedupes_across_posts():
    posts, people = load_records(dataset())
    urls = [p["profile_url"] for p in people]
    assert len(urls) == len(set(urls))


def test_posts_are_ordered_newest_first():
    posts, people = load_records(dataset())
    dates = [p["date"] for p in posts]
    assert dates == sorted(dates, reverse=True)


def test_rejects_commenter_without_profile_link():
    raw = dataset()
    raw["posts"][0]["commenters"].append({"name": "Missing URL"})
    _, people = load_records(raw)
    assert all(person["profile_url"] for person in people)
    assert len(people) == len({person["profile_url"] for person in people})

def test_rejects_duplicate_post_url():
    raw = dataset()
    raw["posts"].append(raw["posts"][0])
    with pytest.raises(ValueError, match="Duplicate post_url"):
        load_records(raw)

def test_rejects_malformed_commenters_array():
    raw = dataset()
    raw["posts"][0]["commenters"] = "not-a-list"
    with pytest.raises(ValueError, match="commenters must be an array"):
        load_records(raw)


def test_rejects_invalid_iso_date():
    raw = dataset()
    raw["posts"][0]["date"] = "not-a-date"
    with pytest.raises(ValueError, match="Invalid date"):
        load_records(raw)


def test_rejects_invalid_post_url():
    raw = dataset()
    raw["posts"][0]["post_url"] = "not-a-url"
    with pytest.raises(ValueError, match="HTTP"):
        load_records(raw)


def test_rejects_blank_search_phrase():
    posts, people = load_records(dataset())
    with pytest.raises(ValueError, match="Search phrase cannot be empty"):
        analyse_and_rank("   ", posts, people, encoder=TinyEncoder())


def test_empty_commenters_returns_empty_ranking():
    posts, _ = load_records(dataset())
    ranked, post_rows = analyse_and_rank(
        "K12 B2B Sales",
        posts,
        [],
        encoder=TinyEncoder(),
    )
    assert ranked == []
    assert len(post_rows) == 5
    assert all(row["commenter_count"] == 0 for row in post_rows)


def test_semantic_score_is_explicitly_labelled():
    posts, people = load_records(dataset())
    ranked, _ = analyse_and_rank(
        "K12 B2B Sales",
        posts,
        people,
        encoder=TinyEncoder(),
    )
    assert all(0 <= item["relevance_score"] <= 100 for item in ranked)
    assert [x["rank"] for x in ranked] == list(range(1, len(ranked) + 1))


def test_rejects_invalid_embedding_output():
    class BadEncoder:
        def encode(self, texts, normalize_embeddings=True):
            return np.array([[1.0, 0.0]])

    posts, people = load_records(dataset())
    with pytest.raises(ValueError, match="invalid vectors"):
        analyse_and_rank(
            "K12 B2B Sales",
            posts,
            people,
            encoder=BadEncoder(),
        )

def test_loads_application_export_json_with_commenter_traceability():
    raw = dataset()
    posts, original_commenters = load_records(raw)

    exported = {
        "phrase": "K12 B2B Sales",
        "source": "SYNTHETIC TEST DATA",
        "posts": [
            {
                **post,
                "commenter_count": sum(
                    post["post_url"] in person["commented_on"]
                    for person in original_commenters
                ),
            }
            for post in posts
        ],
        "commenters": [
            {
                "name": person["name"],
                "profile_url": person["profile_url"],
                "current_role": person["role"],
                "organisation": person["organisation"],
                "location": person["location"],
                "school_ecosystem_indicators": person["bio"],
                "commented_on_posts": "; ".join(person["commented_on"]),
                "relevance_score": 10,
                "explanation": "Synthetic test explanation",
            }
            for person in original_commenters
        ],
    }

    loaded_posts, loaded_commenters = load_records(exported)
    validate_records(loaded_posts, loaded_commenters)

    assert len(loaded_posts) == 5
    assert len(loaded_commenters) == 5
    assert len({
        person["profile_url"] for person in loaded_commenters
    }) == 5

    for person in loaded_commenters:
        assert person["role"]
        assert person["commented_on"]
        assert all(
            url in {post["post_url"] for post in loaded_posts}
            for url in person["commented_on"]
        )


def test_generic_founder_does_not_trigger_education_indicator():
    assert "Education entrepreneurship" not in _indicators(
        "Founder at Sol Gravitas; market research and intelligence"
    )


def test_generic_advisor_does_not_trigger_education_advisory():
    assert "Education advisory" not in _indicators(
        "Business advisor and strategic partnerships"
    )


def test_explicit_school_leadership_is_detected():
    assert "School leadership" in _indicators(
        "School principal and trustee"
    )


def test_edtech_context_is_detected():
    assert "Education entrepreneurship" in _indicators(
        "Founder of an EdTech company"
    )


def test_synthetic_fixture_includes_explicit_collection_notes():
    raw = dataset()
    notes = raw.get("collection_notes", {})
    assert notes["source"].startswith("SYNTHETIC TEST DATA")
    assert "fictional" in notes["date_note"].lower()
    assert "synthetic" in notes["completeness"].lower()
    assert notes["excluded_records"] == []



def test_profile_without_professional_context_has_no_relevance_score():
    posts, people = load_records(dataset())
    people[0].update({
        "name": "",
        "role": "",
        "organisation": "",
        "location": "",
        "bio": "",
    })

    ranked, _ = analyse_and_rank(
        "K12 B2B Sales",
        posts,
        people,
        encoder=TinyEncoder(),
    )

    unscored = next(
        item for item in ranked
        if item["profile_url"] == people[0]["profile_url"]
    )
    assert unscored["persona"] == "none"
    assert unscored["persona_confidence"] == "low"
    assert "Low match" in unscored["explanation"]


def test_profile_with_professional_context_is_scored():
    posts, people = load_records(dataset())
    ranked, _ = analyse_and_rank(
        "K12 B2B Sales",
        posts,
        people,
        encoder=TinyEncoder(),
    )

    assert all(item["semantic_similarity_score"] is not None for item in ranked)



def test_profile_category_uses_only_explicit_school_indicators():
    from discovery import _profile_category

    assert _profile_category("") == "Other / unclassified"
    assert _profile_category("Founder; market research") == "Other / unclassified"
    assert _profile_category("Education entrepreneurship") == "Education entrepreneurship"
    assert _profile_category("School leadership") == "School leadership"
    assert _profile_category("Multi-school relationships") == "Multi-school relationships"


def test_minmax_scores_follow_raw_scoring_order():
    from discovery import _minmax
    scaled = _minmax([0.2, 0.5, 0.3])
    assert scaled == [0.0, 100.0, 33.33333333333333]
    assert scaled[1] > scaled[2] > scaled[0]


def test_persona_scoring_returns_ranked_order_and_explanation():
    posts, people = load_records(dataset())
    ranked, _ = analyse_and_rank("K12 B2B Sales", posts, people, encoder=TinyEncoder())
    assert [x["rank"] for x in ranked] == list(range(1, len(ranked) + 1))
    assert all(x["persona"] in {"consultant", "former principal", "director", "owner", "trustee", "edu-entrepreneur", "multi-school professional", "school decision-maker connection", "none"} for x in ranked)
    assert all(x["explanation"] for x in ranked)


def test_missing_profile_url_is_excluded_from_rankable_people():
    raw = dataset()
    raw["posts"][0]["commenters"].append({"name": "No profile URL", "comment_text": "School partnerships"})
    _, people = load_records(raw)
    assert all(x["name"] != "No profile URL" for x in people)
