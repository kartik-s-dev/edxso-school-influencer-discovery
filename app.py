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
    page_title="SchoolIntel | Influencer Discovery",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# A restrained SaaS visual system: ink/navy, cool surfaces, violet accent.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --ink:#172033; --muted:#68758b; --line:#e6eaf1; --accent:#6558e8; --accent2:#8b7cf6; --surface:#ffffff; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:linear-gradient(180deg,#f7f8fc 0%,#f4f6fb 100%); color:var(--ink); }
    [data-testid="stHeader"] { background:rgba(247,248,252,.88); }
    [data-testid="stSidebar"] { background:#111a2d; border-right:1px solid #202b42; }
    [data-testid="stSidebar"] * { color:#e9edfa !important; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#aeb9d0 !important; }
    [data-testid="stSidebar"] hr { border-color:#29354d; }
    .block-container { max-width:1440px; padding-top:2rem; padding-bottom:3rem; }
    h1,h2,h3 { font-family:'Manrope',sans-serif !important; letter-spacing:-.035em; color:#172033; }
    h1 { font-size:2.15rem !important; font-weight:800 !important; }
    h2 { font-size:1.35rem !important; font-weight:750 !important; margin-top:1.4rem !important; }
    h3 { font-size:1.05rem !important; font-weight:700 !important; }
    p, label, .stCaption { color:#64718a; }
    [data-testid="stMetric"] { background:#fff; border:1px solid var(--line); padding:18px 20px; border-radius:16px; box-shadow:0 5px 18px rgba(25,39,68,.045); }
    [data-testid="stMetricLabel"] p { color:#77839a !important; font-size:.78rem !important; font-weight:700 !important; text-transform:uppercase; letter-spacing:.07em; }
    [data-testid="stMetricValue"] { color:#18243b !important; font-family:'Manrope',sans-serif; font-weight:800; }
    [data-testid="stVerticalBlockBorderWrapper"] { border-color:#e7ebf3 !important; border-radius:16px !important; background:#fff; box-shadow:0 5px 18px rgba(25,39,68,.035); }
    div[data-testid="stExpander"] { border:1px solid var(--line); border-radius:14px; background:#fff; }

    /* High-contrast controls: explicit foreground/background for Streamlit versions and themes. */
    [data-testid="stButton"] > button,
    [data-testid="stDownloadButton"] > button {
      border-radius:10px !important;
      font-weight:700 !important;
      min-height:2.85rem !important;
      border:1px solid #cbd3e2 !important;
      background:#ffffff !important;
      color:#26334b !important;
      opacity:1 !important;
      transition:all .18s ease;
    }
    [data-testid="stButton"] > button p,
    [data-testid="stDownloadButton"] > button p,
    [data-testid="stButton"] > button span,
    [data-testid="stDownloadButton"] > button span {
      color:inherit !important;
      opacity:1 !important;
      font-weight:700 !important;
    }
    [data-testid="stButton"] > button[kind="primary"],
    [data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
    [data-testid="stButton"] button[kind="primary"] {
      background:#5b4bd8 !important;
      background-image:linear-gradient(110deg,#5143c9 0%,#7161e8 100%) !important;
      border:1px solid #5143c9 !important;
      color:#ffffff !important;
      box-shadow:0 7px 18px rgba(81,67,201,.28) !important;
    }
    [data-testid="stButton"] > button[kind="primary"] *,
    [data-testid="stButton"] > button[data-testid="stBaseButton-primary"] *,
    [data-testid="stButton"] button[kind="primary"] * {
      color:#ffffff !important;
      opacity:1 !important;
    }
    [data-testid="stButton"] > button:disabled {
      background:#e5e7ef !important;
      border-color:#d6dae5 !important;
      color:#68738a !important;
      box-shadow:none !important;
      opacity:1 !important;
      cursor:not-allowed !important;
    }
    [data-testid="stButton"] > button:disabled *,
    [data-testid="stButton"] > button:disabled p {
      color:#68738a !important;
      opacity:1 !important;
    }
    [data-testid="stButton"] > button:hover:not(:disabled),
    [data-testid="stDownloadButton"] > button:hover {
      transform:translateY(-1px);
      border-color:#a99ff5 !important;
      box-shadow:0 6px 16px rgba(37,49,80,.12) !important;
    }
    [data-testid="stButton"] > button[kind="primary"]:hover:not(:disabled) {
      background:#4638bd !important;
      background-image:linear-gradient(110deg,#4638bd 0%,#6251dc 100%) !important;
    }
    [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:12px; overflow:hidden; }
    input, textarea, [data-baseweb="select"]>div { border-radius:10px !important; }
    .hero { padding:26px 30px; border-radius:20px; background:linear-gradient(115deg,#17233c 0%,#28365b 58%,#5146a8 100%); color:#fff; margin:0 0 22px 0; box-shadow:0 14px 34px rgba(28,39,75,.16); }
    .hero-kicker { color:#bfc8e7; font-size:.72rem; text-transform:uppercase; letter-spacing:.16em; font-weight:700; }
    .hero-title { color:#fff; font:800 1.85rem 'Manrope',sans-serif; letter-spacing:-.04em; margin:.35rem 0 .45rem; }
    .hero-copy { color:#d4dbef; font-size:.94rem; max-width:760px; }
    .pill { display:inline-block; border:1px solid rgba(255,255,255,.24); color:#f0efff; border-radius:999px; padding:5px 10px; font-size:.72rem; font-weight:700; margin-top:14px; }
    .section-eyebrow { color:#7a6df0; text-transform:uppercase; font-size:.7rem; font-weight:800; letter-spacing:.13em; margin-bottom:3px; }
    .workflow { display:flex; gap:8px; align-items:center; margin:18px 0 22px; flex-wrap:wrap; }
    .workflow-step { display:flex; align-items:center; gap:7px; color:#67738a; background:#fff; border:1px solid #e5e9f1; border-radius:10px; padding:8px 11px; font-size:.76rem; font-weight:700; }
    .workflow-num { display:grid; place-items:center; width:22px; height:22px; border-radius:7px; background:#eeecff; color:#5c50dc; font-size:.7rem; }
    .workflow-arrow { color:#b0b8c8; }
    .note { background:#f0efff; border:1px solid #e1ddff; color:#5147a6; border-radius:12px; padding:12px 15px; font-size:.84rem; }
    .muted-small { color:#8792a6; font-size:.78rem; }
    @media (max-width: 800px) {
      .block-container { padding:1rem .8rem 2rem; }
      .hero { padding:21px 19px; }
      .hero-title { font-size:1.45rem; }
      h1 { font-size:1.7rem !important; }
      [data-testid="stMetric"] { padding:13px; }
    }
    @media (prefers-reduced-motion: reduce) { * { transition:none !important; animation:none !important; } }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar: compact product navigation and data controls.
with st.sidebar:
    st.markdown("## 🎓 SchoolIntel")
    st.markdown("<span style='color:#aeb9d0;font-size:.72rem;letter-spacing:.12em'>DISCOVERY WORKSPACE</span>", unsafe_allow_html=True)
    st.divider()
    st.markdown("**WORKSPACE**")
    st.markdown("◉  Overview")
    st.markdown("⌕  Discovery")
    st.markdown("▤  Ranked people")
    st.markdown("⇩  Exports")
    st.divider()
    st.markdown("**DATA SOURCE**")
    source = st.radio(
        "Choose dataset",
        ["Upload JSON dataset", "Synthetic test dataset (development only)"],
        index=0,
        index=0,
        index=0,
        label_visibility="collapsed",
    )
    upload = (
        st.file_uploader("Upload JSON", type=["json"], max_upload_size=10)
        if source.startswith("Upload")
        else None
    )
    st.divider()
    st.caption("EDXSO assignment MVP · Responsible data access")
    st.caption("No live LinkedIn search, scraping or login automation.")

st.warning(
    "FINAL-ROUND DATA REQUIREMENT: This app currently analyses supplied JSON; it does not discover LinkedIn posts or retrieve comments live. "
    "Use only data collected through a method you are authorised to use. Uploaded data is not independently verified. "
    "The synthetic fixture is for software testing only and must not be presented as real LinkedIn data."
)

st.warning(
    "FINAL-ROUND DATA REQUIREMENT: This app analyses supplied JSON only; it does not discover LinkedIn posts or retrieve comments live. "
    "Uploaded data is not independently verified. The synthetic fixture is for software testing only and must not be presented as real LinkedIn data."
)

st.warning("FINAL-ROUND DATA REQUIREMENT: This app analyses supplied JSON only; it does not discover LinkedIn posts or retrieve comments live. Uploaded data is not independently verified. The synthetic fixture is for software testing only and must not be presented as real LinkedIn data.")

st.markdown(
    """
    <div class="hero">
      <div class="hero-kicker">AI-powered education ecosystem intelligence</div>
      <div class="hero-title">Discover the people shaping school networks.</div>
      <div class="hero-copy">Turn a search phrase and an authorised post dataset into traceable, semantically ranked professional profiles.</div>
      <span class="pill">✦ Semantic discovery workspace</span>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="workflow">
      <div class="workflow-step"><span class="workflow-num">1</span> Phrase</div><span class="workflow-arrow">›</span>
      <div class="workflow-step"><span class="workflow-num">2</span> Posts</div><span class="workflow-arrow">›</span>
      <div class="workflow-step"><span class="workflow-num">3</span> Commenters</div><span class="workflow-arrow">›</span>
      <div class="workflow-step"><span class="workflow-num">4</span> AI analysis</div><span class="workflow-arrow">›</span>
      <div class="workflow-step"><span class="workflow-num">5</span> Ranking</div><span class="workflow-arrow">›</span>
      <div class="workflow-step"><span class="workflow-num">6</span> Export</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="section-eyebrow">DISCOVERY CONFIGURATION</div>', unsafe_allow_html=True)
st.title("Workspace overview")
left, right = st.columns([3, 1])
with left:
    phrase = st.text_input("Search phrase", value="K12 B2B Sales", placeholder="e.g. K12 B2B Sales")
with right:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    run_clicked = st.button("✦  Run AI ranking", type="primary", use_container_width=True, disabled=not phrase.strip())

if source.startswith("Upload") and upload is None:
    st.info("Upload a JSON dataset collected through a method you are authorised to use, following docs/DATA_SCHEMA.md. The app cannot independently verify the source or completeness.")
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)
    st.stop()

try:
    if upload is not None:
        payload = upload.getvalue()
        source_label = "USER-UPLOADED JSON — source, authenticity, authorisation and completeness not independently verified"
    else:
        payload = (ROOT / "data" / "sample_dataset.json").read_bytes()
        source_label = "SYNTHETIC TEST DATA — development fixture only; not genuine LinkedIn data"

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

is_synthetic = "SYNTHETIC" in source_label.upper()
status_text = "DEVELOPMENT ONLY · synthetic fictional records" if is_synthetic else "Uploaded dataset · source and permissions not independently verified"
st.markdown(
    f'<div class="note">ⓘ <b>{status_text}</b> &nbsp;·&nbsp; {len(posts)} supplied posts &nbsp;·&nbsp; {len(commenters)} commenters with profile URLs. This workspace does not perform live LinkedIn search.</div>',
    unsafe_allow_html=True,
)

if any(collection_notes.get(key) for key in ("source", "date_note", "completeness")):
    with st.expander("Dataset provenance & limitations", expanded=True):
        if collection_notes.get("source"):
            st.markdown(f"**Data provenance:** {collection_notes['source']}")
        elif source_label:
            st.markdown(f"**Data provenance:** {source_label}")
        if collection_notes.get("date_note"):
            st.markdown(f"**Date accuracy:** {collection_notes['date_note']}")
        if collection_notes.get("completeness"):
            st.markdown(f"**Comment/profile completeness:** {collection_notes['completeness']}")

if collection_notes.get("excluded_records"):
    with st.expander("Unresolved records — excluded from structured ranking"):
        for index, record in enumerate(collection_notes["excluded_records"], start=1):
            st.text(f"{index}. {record}")

current_result_key = (phrase.strip(), source, dataset_fingerprint)
if st.session_state.get("result_key") != current_result_key:
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)

if run_clicked:
    with st.spinner("Encoding professional context and ranking commenters…"):
        try:
            result = run_discovery(payload=payload, source_label=source_label, phrase=phrase.strip())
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
            st.info("Check dependencies and ensure the configured Sentence Transformers model is available locally or downloadable.")

if "result" in st.session_state:
    ranked, post_rows, display, used_phrase, label = st.session_state["result"]
    school_indicator_count = sum(bool(row.get("school_ecosystem_indicators")) for row in display)
    scored_values = [
        float(row["relevance_score"])
        for row in display
        if row.get("relevance_score") is not None
    ]
    avg_score = sum(scored_values) / len(scored_values) if scored_values else None

    st.markdown('<div class="section-eyebrow">SUPPLIED-DATA ANALYSIS RESULTS</div>', unsafe_allow_html=True)
    st.subheader("Your discovery snapshot")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Supplied posts", len(post_rows), help="Posts loaded from the selected dataset.")
    m2.metric("Unique commenters", len(display), help="Profiles deduplicated by profile URL.")
    m3.metric("School indicators", school_indicator_count, help="Profiles with one or more supplied-text evidence cues.")
    m4.metric("Average relevance", f"{avg_score:.1f}/100" if avg_score is not None else "N/A", help=f"Mean semantic similarity estimate across {len(scored_values)} profiles with professional context; not a probability.")

    st.markdown('<div class="section-eyebrow">SOURCE MATERIAL</div>', unsafe_allow_html=True)
    st.subheader("Supplied posts")
    st.caption(f'Phrase: **{used_phrase}**  ·  Source: {label}')
    st.dataframe(
        pd.DataFrame(post_rows).rename(columns={"commenter_count": "identified_profile_count"}),
        use_container_width=True,
        hide_index=True,
    )

    st.markdown('<div class="section-eyebrow">PEOPLE INTELLIGENCE</div>', unsafe_allow_html=True)
    st.subheader("Ranked commenters")
    if ranked:
        chart_frame = pd.DataFrame(display)
        if "relevance_score" in chart_frame.columns and "name" in chart_frame.columns:
            chart_data = chart_frame[["name", "relevance_score"]].copy()
            chart_data["relevance_score"] = pd.to_numeric(chart_data["relevance_score"], errors="coerce")
            chart_data = chart_data.dropna().set_index("name")
            if not chart_data.empty:
                with st.container(border=True):
                    st.markdown("**Relevance distribution**")
                    st.caption("Semantic similarity estimates for the currently loaded dataset.")
                    st.bar_chart(chart_data.head(10), y="relevance_score", height=230, color="#7668e8")
        st.dataframe(pd.DataFrame(display), use_container_width=True, hide_index=True)
        st.caption("Scores are semantic similarity estimates, not probabilities, verified buying intent or personal endorsements. School ecosystem indicators are evidence cues, not verified credentials. Missing profile fields remain blank.")

        st.markdown('<div class="section-eyebrow">TAKE YOUR RESULTS</div>', unsafe_allow_html=True)
        st.subheader("Export discovery results")
        json_bytes = json.dumps(
            {"phrase": used_phrase, "source": label, "posts": post_rows, "commenters": display, "collection_notes": collection_notes},
            indent=2, ensure_ascii=False,
        ).encode("utf-8")
        csv_bytes = sanitise_csv_dataframe(pd.DataFrame(display)).to_csv(index=False).encode("utf-8-sig")
        e1, e2 = st.columns(2)
        with e1:
            with st.container(border=True):
                st.markdown("**CSV · Ranked profiles**")
                st.caption("Spreadsheet-friendly commenter list with source-post traceability.")
                st.download_button("↓  Download CSV", csv_bytes, "ranked_commenters.csv", "text/csv", use_container_width=True)
        with e2:
            with st.container(border=True):
                st.markdown("**JSON · Full discovery**")
                st.caption("Posts, ranked commenters, phrase, and provenance metadata.")
                st.download_button("↓  Download JSON", json_bytes, "discovery_results.json", "application/json", use_container_width=True)
    else:
        st.info("No commenters with profile URLs were present in the supplied records.")

else:
    st.markdown('<div class="section-eyebrow">READY WHEN YOU ARE</div>', unsafe_allow_html=True)
    st.subheader("Run your first analysis")
    st.markdown(
        """
        <div style="background:#fff;border:1px solid #e6eaf1;border-radius:16px;padding:22px 24px;">
          <div style="font-size:1.5rem;margin-bottom:8px">✦</div>
          <b style="color:#172033">Your workspace is ready</b>
          <p style="color:#748097;margin:.45rem 0 0">Choose an authorised dataset, enter a phrase, and run AI ranking to inspect source posts, deduplicated commenters, relevance evidence, and exportable results.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with st.expander("Data access, responsible use & limitations"):
    st.markdown("""
- No LinkedIn login automation, scraping, CAPTCHA bypass or access-control circumvention is performed.
- The application processes uploaded JSON; it does not independently verify the source, authenticity, authorisation or completeness of those records.
- Five supplied posts are validated for the workflow; completeness of comments depends on the uploaded source dataset.
- This application does not independently discover the five most recent LinkedIn posts.
- The embedding model analyses supplied professional-context text. It does not verify identity, employment or school relationships.
- For production phrase-based discovery and comment retrieval, obtain permitted official API access or a licensed provider contract, then implement its documented API.
- User-supplied data authorisation and completeness are not independently verified by this application.
- Supply only the minimum personal data needed; establish retention and consent rules before production use.
""")
