from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from connectors.json_connector import JsonDataConnector
from services.discovery_service import run_discovery
from services.export_service import sanitise_csv_dataframe

ROOT = Path(__file__).parent

st.set_page_config(
    page_title="School Influencer Discovery",
    page_icon="🎓",
    layout="wide",
)

st.title("LinkedIn School Influencer Discovery Tool")
st.caption(
    "Phrase → Supplied Posts → Commenters → AI Analysis → Ranking → Export"
)

st.warning(
    "Data integrity: this application does not scrape LinkedIn. "
    "Use authorised provider data or manually supplied/exported records. "
    "The included fixture is synthetic test data, not real people or LinkedIn activity."
)

phrase = st.text_input("Search phrase", value="K12 B2B Sales")

source = st.radio(
    "Data source",
    [
        "Included synthetic test dataset",
        "Upload authorised JSON dataset",
    ],
    horizontal=True,
)

upload = (
    st.file_uploader("Upload JSON", type=["json"], max_upload_size=10)
    if source.startswith("Upload")
    else None
)

if source.startswith("Upload") and upload is None:
    st.info("Upload a JSON file using the schema in docs/DATA_SCHEMA.md.")
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)
    st.stop()

try:
    if upload is not None:
        payload = upload.getvalue()
        source_label = (
            "USER-SUPPLIED DATA — authorisation and completeness not independently verified"
        )
    else:
        fixture_path = ROOT / "data" / "sample_dataset.json"
        payload = fixture_path.read_bytes()
        source_label = "SYNTHETIC TEST DATA — not genuine LinkedIn data"

    dataset = JsonDataConnector(source_label).load(payload)
    posts = dataset.posts
    commenters = dataset.commenters
    source_label = dataset.source_label
    dataset_fingerprint = dataset.dataset_fingerprint
    raw_dataset = json.loads(payload.decode("utf-8-sig"))
    collection_notes = raw_dataset.get("collection_notes", {})

except Exception as exc:
    st.error(f"Dataset validation failed: {exc}")
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)
    st.stop()

st.caption(
    f"Dataset status: **{source_label}** · "
    f"{len(posts)} posts · {len(commenters)} commenters with profile URLs"
)

if any(
    collection_notes.get(key)
    for key in ("source", "date_note", "completeness")
):
    with st.expander("Dataset provenance & limitations", expanded=True):
        if collection_notes.get("source"):
            st.markdown(f"**Data provenance:** {collection_notes['source']}")
        elif source_label:
            st.markdown(f"**Data provenance:** {source_label}")

        if collection_notes.get("date_note"):
            st.markdown(f"**Date accuracy:** {collection_notes['date_note']}")

        if collection_notes.get("completeness"):
            st.markdown(
                f"**Comment/profile completeness:** {collection_notes['completeness']}"
            )

if collection_notes.get("excluded_records"):
    with st.expander("Unresolved records - not included in AI ranking"):
        for index, record in enumerate(collection_notes["excluded_records"], start=1):
            st.text(f"{index}. {record}")

current_result_key = (
    phrase.strip(),
    source,
    dataset_fingerprint,
)

if st.session_state.get("result_key") != current_result_key:
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)

if st.button(
    "Run discovery and AI ranking",
    type="primary",
    disabled=not phrase.strip(),
):
    with st.spinner("Encoding professional context and ranking commenters…"):
        try:
            result = run_discovery(
                payload=payload,
                source_label=source_label,
                phrase=phrase.strip(),
            )

            st.session_state["result"] = (
                result.ranked_commenters,
                result.post_rows,
                result.export_data,
                phrase.strip(),
                result.source_label,
            )
            st.session_state["result_key"] = current_result_key

        except Exception as exc:
            st.error(f"AI analysis could not run: {exc}")
            st.info(
                "Check the installed dependencies and ensure the configured "
                "Sentence Transformers model is available locally or downloadable."
            )

if "result" in st.session_state:
    ranked, post_rows, display, used_phrase, label = st.session_state["result"]

    st.subheader("1 · Supplied posts")
    st.caption(f"Phrase: {used_phrase} · Source: {label}")

    st.dataframe(
        pd.DataFrame(post_rows).rename(
            columns={"commenter_count": "identified_profile_count"}
        ),
        width="stretch",
        hide_index=True,
    )

    st.subheader("2 · Ranked commenters")

    if ranked:
        st.dataframe(
            pd.DataFrame(display),
            width="stretch",
            hide_index=True,
        )

        st.subheader("3 · Export")

        csv_bytes = (
            sanitise_csv_dataframe(pd.DataFrame(display))
            .to_csv(index=False)
            .encode("utf-8-sig")
        )

        json_bytes = json.dumps(
            {
                "phrase": used_phrase,
                "source": label,
                "posts": post_rows,
                "commenters": display,
                "collection_notes": collection_notes,
            },
            indent=2,
            ensure_ascii=False,
        ).encode("utf-8")

        c1, c2 = st.columns(2)

        c1.download_button(
            "Download CSV",
            csv_bytes,
            "ranked_commenters.csv",
            "text/csv",
            width="stretch",
        )

        c2.download_button(
            "Download JSON",
            json_bytes,
            "discovery_results.json",
            "application/json",
            width="stretch",
        )

    else:
        st.info("No commenters were present in the supplied records.")

    st.caption(
        "Semantic similarity scores are estimates, not probabilities, "
        "verified buying intent or personal endorsements. "
        "School ecosystem indicators are evidence cues, not verified credentials. "
        "Missing profile fields remain blank."
    )

with st.expander("Data access and limitations"):
    st.markdown("""
- No LinkedIn login automation, scraping, CAPTCHA bypass or access-control circumvention is performed.
- The MVP processes authorised JSON records supplied by the user or a compliant data provider.
- Five supplied posts are validated for the assignment workflow; completeness of comments depends on the source dataset.
- This application does not independently discover the five most recent LinkedIn posts.
- The embedding model analyses supplied professional-context text. It does not verify identity, employment or school relationships.
- For production phrase-based discovery and comment retrieval, obtain permitted official API access or a licensed provider contract, then implement its documented API.
- User-supplied data authorisation and completeness are not independently verified by this application.
- Supply only the minimum personal data needed; establish retention and consent rules before production use.
""")
