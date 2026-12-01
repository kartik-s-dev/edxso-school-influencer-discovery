from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from discovery import (
    load_records,
    analyse_and_rank,
    export_rows,
    validate_records,
)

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
    st.file_uploader("Upload JSON", type=["json"])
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
        upload_bytes = upload.getvalue()
        raw = json.loads(upload_bytes.decode("utf-8-sig"))
        source_label = (
            "USER-SUPPLIED DATA — authorisation and completeness not independently verified"
        )
        dataset_fingerprint = hashlib.sha256(upload_bytes).hexdigest()
    else:
        fixture_path = ROOT / "data" / "sample_dataset.json"
        fixture_bytes = fixture_path.read_bytes()
        raw = json.loads(fixture_bytes.decode("utf-8"))
        source_label = "SYNTHETIC TEST DATA — not genuine LinkedIn data"
        dataset_fingerprint = hashlib.sha256(fixture_bytes).hexdigest()

    posts, commenters = load_records(raw)
    validate_records(posts, commenters)

except Exception as exc:
    st.error(f"Dataset validation failed: {exc}")
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)
    st.stop()

st.caption(
    f"Dataset status: **{source_label}** · "
    f"{len(posts)} posts · {len(commenters)} unique commenters"
)

# Results belong only to the exact phrase, source and dataset used.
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
            ranked, post_rows = analyse_and_rank(
                phrase.strip(),
                posts,
                commenters,
            )

            st.session_state["result"] = (
                ranked,
                post_rows,
                phrase.strip(),
                source_label,
            )
            st.session_state["result_key"] = current_result_key

        except Exception as exc:
            st.error(f"AI analysis could not run: {exc}")
            st.info(
                "Check the installed dependencies and ensure the configured "
                "Sentence Transformers model is available locally or downloadable."
            )

if "result" in st.session_state:
    ranked, post_rows, used_phrase, label = st.session_state["result"]

    st.subheader("1 · Supplied posts")
    st.caption(f"Phrase: {used_phrase} · Source: {label}")

    st.dataframe(
        pd.DataFrame(post_rows),
        width="stretch",
        hide_index=True,
    )

    st.subheader("2 · Ranked commenters")

    if ranked:
        display = export_rows(ranked)

        st.dataframe(
            pd.DataFrame(display),
            width="stretch",
            hide_index=True,
        )

        st.subheader("3 · Export")

        csv_bytes = (
            pd.DataFrame(display)
            .to_csv(index=False)
            .encode("utf-8-sig")
        )

        json_bytes = json.dumps(
            {
                "phrase": used_phrase,
                "source": label,
                "posts": post_rows,
                "commenters": display,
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
