from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from connectors.json_connector import JsonDataConnector
from services.discovery_service import run_discovery
from services.export_service import sanitise_csv_dataframe

ROOT = Path(__file__).parent

st.set_page_config(page_title="SchoolIntel | Discovery", page_icon="◈", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root{--bg:#05070d;--panel:#0b111d;--panel2:#101827;--line:#1b2a3c;--text:#edf5ff;--muted:#8494aa;--cyan:#42d9f5;--purple:#9275ff;--green:#46d6a0;--amber:#f5bd62}
html,body,[class*="css"]{font-family:Inter,sans-serif}
.stApp{background:radial-gradient(ellipse at 18% 0%,#101b31 0%,#070b14 42%,#05070d 78%);color:var(--text)}
[data-testid="stHeader"]{background:rgba(5,7,13,.9)}
.block-container{max-width:1600px;padding-top:1.25rem;padding-bottom:3rem}
h1,h2,h3,p,label{color:var(--text)}
h1{font-size:1.8rem!important;font-weight:800!important;letter-spacing:-.04em}
h2{font-size:1.12rem!important;font-weight:700!important}
h3{font-size:.95rem!important}
[data-testid="stSidebar"]{background:#080e18;border-right:1px solid #182538}
[data-testid="stSidebar"] *{color:#dbe8f7}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#8294aa}
[data-testid="stMetric"]{background:linear-gradient(145deg,#101a29,#0b111c);border:1px solid #1d3045;padding:13px 16px;border-radius:14px}
[data-testid="stMetricLabel"] p{color:#8194aa!important;font-size:.7rem!important;text-transform:uppercase;letter-spacing:.1em;font-weight:700}
[data-testid="stMetricValue"]{color:#f2f8ff!important;font-weight:800}
[data-testid="stVerticalBlockBorderWrapper"]{background:linear-gradient(145deg,rgba(16,26,41,.96),rgba(9,15,25,.96));border:1px solid #1b2a3d!important;border-radius:16px!important}
[data-testid="stButton"]>button,[data-testid="stDownloadButton"]>button{background:#101b2b!important;color:#dcecff!important;border:1px solid #294057!important;border-radius:10px!important;font-weight:650;min-height:2.5rem}
[data-testid="stButton"]>button:hover,[data-testid="stDownloadButton"]>button:hover{border-color:#42d9f5!important;color:#fff!important;box-shadow:0 0 18px #42d9f522}
[data-testid="stButton"]>button[kind="primary"]{background:linear-gradient(100deg,#6047d9,#347dce)!important;border:0!important;color:white!important}
[data-testid="stButton"]>button[kind="primary"] *{color:white!important}
[data-testid="stDataFrame"]{border:1px solid #1b2a3d;border-radius:12px;overflow:hidden}
input,textarea,[data-baseweb="select"]>div{background:#0d1624!important;color:#edf5ff!important;border-color:#263a50!important;border-radius:9px!important}
[data-testid="stRadio"] label{color:#dce7f5!important}
[data-testid="stAlert"]{background:#171421;border:1px solid #51432b;color:#f5d9a4;border-radius:12px}
.eyebrow{color:#54d7ee;font-size:.67rem;letter-spacing:.16em;font-weight:800;text-transform:uppercase}
.brand{font-size:1.03rem;font-weight:800;letter-spacing:-.03em;color:#f5f8ff}
.topline{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px 18px;min-width:0;box-sizing:border-box;white-space:normal;overflow:visible;border:1px solid #1a2a3d;background:#09111d;border-radius:15px;padding:12px 17px;margin-bottom:18px}.topline>div:first-child{display:flex;align-items:center;flex-wrap:wrap;gap:4px 8px;min-width:0;max-width:100%;line-height:1.5}.topline>div:last-child{margin-left:auto;white-space:normal;text-align:right;overflow-wrap:anywhere}@media(max-width:640px){.topline{padding:11px 13px}.topline>div:last-child{margin-left:0;text-align:left}.topline .muted{font-size:.72rem}}
.hero{border:1px solid #1c3449;background:radial-gradient(circle at 85% 10%,#263064 0%,transparent 38%),linear-gradient(110deg,#0c1726,#0a101d);border-radius:18px;padding:20px 23px;margin-bottom:16px}
.hero h1{margin:.25rem 0 .35rem}
.muted{color:#8da0b8;font-size:.8rem}
.panel-title{font-size:.92rem;font-weight:750;color:#f1f7ff}
.node{border:1px solid #29465a;background:linear-gradient(140deg,#102238,#0b1522);border-radius:12px;padding:11px 12px;margin:5px 0}
.node small{color:#8ea4ba}
.tag{display:inline-block;border:1px solid #27475b;border-radius:99px;padding:3px 8px;color:#5edbf0;font-size:.65rem;margin:3px 3px 3px 0}
.bigscore{font-size:2.4rem;font-weight:800;letter-spacing:-.06em;color:#5ce0ef}
.ai-box{border:1px solid #29335a;background:linear-gradient(135deg,#171b36,#101827);border-radius:13px;padding:14px}
div[data-testid="stTabs"] button{color:#9bb0c7!important}
div[data-testid="stTabs"] button[aria-selected="true"]{color:#59dff0!important;border-bottom-color:#59dff0!important}
hr{border-color:#1b2a3d!important}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ◈ SchoolIntel")
    st.caption("EDUCATION ECOSYSTEM INTELLIGENCE")
    st.divider()
    st.markdown("**WORKSPACE**")
    st.markdown("◉  Overview  ·  Discovery  ·  Ranked people")
    st.divider()
    st.markdown("**DATA SOURCE**")
    source = st.radio("Dataset", ["Upload JSON dataset", "Synthetic test dataset (development only)"], index=0, label_visibility="collapsed")
    upload = st.file_uploader("Upload five-post JSON", type=["json"], max_upload_size=10) if source.startswith("Upload") else None
    st.divider()
    st.caption("Responsible data access")
    st.caption("No live LinkedIn search, scraping or login automation.")

header_left, header_right = st.columns([3, 1], vertical_alignment="center")
with header_left:
    st.markdown("### ◈ SCHOOLINTEL")
    st.caption("/ DISCOVERY WORKSPACE")
with header_right:
    st.markdown("<div style='text-align:right;color:#8da0b8;font-size:.8rem'>● LOCAL ANALYSIS　　⌘　　⚙</div>", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">AI-powered school ecosystem intelligence</div>
  <h1>Map the people behind school networks.</h1>
  <div class="muted">Explore supplied post and commenter data, inspect semantic relevance, and export traceable results.</div>
</div>
""", unsafe_allow_html=True)

st.warning("DATA ACCESS NOTICE — This MVP analyses supplied JSON only; it does not discover LinkedIn posts or retrieve comments live. Uploaded records and completeness are not independently verified. Synthetic records are development-only and must not be presented as real LinkedIn data.")

a,b,c = st.columns(3)
with a: phrase = st.text_input("SEARCH INTENT", "K12 B2B Sales")
with b: st.markdown("<div class='muted' style='padding-top:12px'>WORKFLOW</div><b>Posts → Commenters → AI ranking</b>", unsafe_allow_html=True)
with c:
    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    run_clicked = st.button("✦  Run analysis", type="primary", use_container_width=True, disabled=not phrase.strip())

if source.startswith("Upload") and upload is None:
    st.info("Upload a JSON file containing exactly five posts. Follow docs/DATA_SCHEMA.md.")
    st.stop()

try:
    if upload is not None:
        payload = upload.getvalue()
        source_label = "USER-UPLOADED JSON — source, authenticity, authorisation and completeness not independently verified"
    else:
        payload = (ROOT / "data" / "sample_dataset.json").read_bytes()
        source_label = "SYNTHETIC TEST DATA — fictional development fixture; not genuine LinkedIn data"
    dataset = JsonDataConnector(source_label).load(payload)
    posts, commenters = dataset.posts, dataset.commenters
    fingerprint = dataset.dataset_fingerprint
    raw = json.loads(payload.decode("utf-8-sig"))
    notes = raw.get("collection_notes", {})
except Exception as exc:
    st.error(f"Dataset validation failed: {exc}")
    st.stop()

synthetic = "SYNTHETIC" in source_label.upper()
st.markdown(f"<div class='muted'>SOURCE STATUS　<span class='tag'>{'DEVELOPMENT ONLY · SYNTHETIC' if synthetic else 'UPLOADED · UNVERIFIED SOURCE'}</span>　{len(posts)} posts　·　{len(commenters)} unique commenters with profile URLs</div>", unsafe_allow_html=True)
with st.expander("Dataset provenance & limitations"):
    st.write(notes.get("source", source_label))
    st.write(notes.get("date_note", "Date accuracy depends on the supplied dataset."))
    st.write(notes.get("completeness", "Comment completeness is not independently verified."))
    for item in notes.get("excluded_records", []):
        st.write("•", item)

key = (phrase.strip(), source, fingerprint)
if st.session_state.get("result_key") != key:
    st.session_state.pop("result", None)
    st.session_state.pop("result_key", None)

if run_clicked:
    with st.spinner("Embedding professional context and ranking profiles…"):
        try:
            result = run_discovery(payload=payload, source_label=source_label, phrase=phrase.strip())
            st.session_state["result"] = (result.ranked_commenters, result.post_rows, result.export_data, phrase.strip(), result.source_label, notes)
            st.session_state["result_key"] = key
            st.session_state["selected_profile"] = result.ranked_commenters[0]["profile_url"] if result.ranked_commenters else ""
            st.session_state["chat_history"] = []
        except Exception as exc:
            st.error(f"Analysis failed: {exc}")
            st.info("Check dependencies and model availability.")

if "result" not in st.session_state:
    st.markdown("<div class='ai-box'><b>Workspace ready</b><p class='muted'>Select an authorised dataset, enter a phrase and run analysis. The synthetic fixture is for interface and pipeline testing only.</p></div>", unsafe_allow_html=True)
else:
    ranked, post_rows, display, used_phrase, label, collection_notes = st.session_state["result"]
    scores = [float(x["relevance_score"]) for x in display if x.get("relevance_score") is not None]
    avg = sum(scores)/len(scores) if scores else None
    indicators = sum(bool(x.get("school_ecosystem_indicators")) for x in display)
    st.markdown("<div class='eyebrow'>LIVE WORKSPACE　/　RESULTS FROM LOADED DATA</div>", unsafe_allow_html=True)
    m1,m2,m3,m4 = st.columns(4)
    m1.metric("Supplied posts",len(post_rows))
    m2.metric("Unique profiles",len(display))
    m3.metric("School indicators",indicators)
    m4.metric("Avg. relevance",f"{avg:.1f}/100" if avg is not None else "N/A")

    left,right = st.columns([1.55,1], gap="large")
    with left:
        st.markdown("<div class='panel-title'>◉　NETWORK MAP</div><div class='muted'>Select a profile node to inspect its evidence and source links.</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='node' style='text-align:center;border-color:#4c5bd0'><b>◎　{used_phrase}</b><br><small>Search intent · {len(post_rows)} supplied posts</small></div>", unsafe_allow_html=True)
        categories = {
            "School leadership": ["principal","director","owner","trustee","head of school"],
            "Education advisory": ["consultant","advisor","advisory"],
            "Education entrepreneurship": ["founder","entrepreneur","edtech","education"],
            "Other / unclassified": []
        }
        assigned = set()
        for category, terms in categories.items():
            matches = []
            for row in display:
                text = " ".join(str(row.get(k,"")) for k in ("current_role","organisation","school_ecosystem_indicators","explanation")).lower()
                if (any(t in text for t in terms) if terms else True) and row["profile_url"] not in assigned:
                    matches.append(row)
                    assigned.add(row["profile_url"])
            if not matches:
                continue
            st.markdown(f"<div class='muted' style='margin:12px 0 4px'>{category.upper()}　·　{len(matches)} PROFILE(S)</div>", unsafe_allow_html=True)
            cols = st.columns(2)
            for i,row in enumerate(matches):
                with cols[i%2]:
                    chosen = st.session_state.get("selected_profile") == row["profile_url"]
                    label_btn = f"{'◉' if chosen else '○'}  {row.get('name') or 'Name not supplied'}"
                    if st.button(label_btn, key=f"node_{row['profile_url']}", use_container_width=True, type="primary" if chosen else "secondary"):
                        st.session_state["selected_profile"] = row["profile_url"]
                        st.rerun()
                    st.markdown(f"<div class='muted' style='margin:-5px 0 7px 4px'>{row.get('current_role') or 'Role not supplied'} · {row.get('organisation') or 'Organisation not supplied'}</div>", unsafe_allow_html=True)
        with st.expander("Supplied source posts", expanded=False):
            for p in post_rows:
                st.markdown(f"**{p.get('author','Author not supplied')}** · {p.get('date','')}  ")
                st.caption(p.get("snippet",""))
                st.markdown(f"[Open source post]({p.get('post_url','#')})")
                st.divider()

    with right:
        selected = next((x for x in display if x["profile_url"] == st.session_state.get("selected_profile")), display[0] if display else None)
        st.markdown("<div class='panel-title'>▣　PROFILE INTELLIGENCE</div>", unsafe_allow_html=True)
        if selected:
            st.markdown(f"### {selected.get('name') or 'Name not supplied'}")
            st.markdown(f"<div class='muted'>{selected.get('current_role') or 'Role not supplied'} · {selected.get('organisation') or 'Organisation not supplied'}<br>{selected.get('location') or 'Location not supplied'}</div>", unsafe_allow_html=True)
            score = selected.get("relevance_score")
            st.markdown(f"<div class='bigscore'>{f'{float(score):.1f}' if score is not None else 'N/A'}<span style='font-size:.9rem;color:#8da0b8'> / 100</span></div><div class='muted'>Semantic similarity estimate · not a probability</div>", unsafe_allow_html=True)
            st.progress(min(max(float(score or 0)/100,0),1))
            s1,s2 = st.columns(2)
            s1.metric("School cues",len([x for x in str(selected.get("school_ecosystem_indicators","")).split(";") if x.strip()]))
            s2.metric("Source posts",len([x for x in str(selected.get("commented_on_posts","")).split(";") if x.strip()]))
            st.markdown("<div class='ai-box'><div class='eyebrow'>✦ AI ANALYSIS</div><p style='margin:.55rem 0;color:#dbe8f7'>"+str(selected.get("explanation") or "No explanation available.")+"</p></div>", unsafe_allow_html=True)
            cues = [x.strip() for x in str(selected.get("school_ecosystem_indicators","")).split(";") if x.strip()]
            if cues:
                st.markdown(" ".join(f"<span class='tag'>{x}</span>" for x in cues), unsafe_allow_html=True)
            st.markdown(f"[Open LinkedIn profile ↗]({selected.get('profile_url','#')})")
        else:
            st.info("No profile records were supplied.")

    st.markdown("---")
    tab1,tab2 = st.tabs(["✦ My Agent","AI Analysis"])
    with tab1:
        st.caption("Context assistant · responses are generated from this loaded dataset, not an external LLM.")
        prompt = st.text_input("Ask about this dataset", placeholder="e.g. Which profiles have school leadership cues?", key="agent_prompt")
        if st.button("Send message", key="send_agent") and prompt.strip():
            q = prompt.lower()
            if any(word in q for word in ("leadership","principal","trustee","school owner")):
                answer = "; ".join(x.get("name") or "Unnamed profile" for x in display if any(t in " ".join(str(x.get(k,"")) for k in ("current_role","school_ecosystem_indicators")).lower() for t in ("principal","trustee","school owner","school director")))
                answer = "Profiles with leadership-related text: " + (answer or "No matching supplied profile text.")
            elif "post" in q:
                answer = f"The dataset contains {len(post_rows)} supplied posts. The app did not discover these posts live."
            else:
                answer = f"There are {len(display)} unique commenter profiles. Highest available semantic score: {display[0].get('name') or 'Unnamed'} ({display[0].get('relevance_score') if display else 'N/A'}). Review each profile's supplied evidence before using it."
            st.session_state.setdefault("chat_history", []).append((prompt,answer))
        for question,answer in st.session_state.get("chat_history", []):
            st.markdown(f"**You:** {question}")
            st.markdown(f"<div class='ai-box'>{answer}</div>", unsafe_allow_html=True)
    with tab2:
        st.markdown("**Ranking methodology**")
        st.write("Sentence-embedding cosine similarity compares the search phrase with supplied professional-context text. The displayed score is clipped cosine similarity × 100; it is not a probability or verified relevance.")
        st.write("School ecosystem cues are keyword-derived from supplied role, organisation and bio text. They are not credential verification.")
        st.markdown("**Posts and commenter traceability**")
        st.dataframe(pd.DataFrame(post_rows), use_container_width=True, hide_index=True)
        st.dataframe(pd.DataFrame(display), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("<div class='eyebrow'>EXPORT CENTER</div><h3>Take your results with you</h3>", unsafe_allow_html=True)
    json_bytes = json.dumps({"phrase":used_phrase,"source":label,"posts":post_rows,"commenters":display,"collection_notes":collection_notes},indent=2,ensure_ascii=False).encode("utf-8")
    csv_bytes = sanitise_csv_dataframe(pd.DataFrame(display)).to_csv(index=False).encode("utf-8-sig")
    x1,x2 = st.columns(2)
    with x1: st.download_button("↓　Download ranked profiles · CSV",csv_bytes,"ranked_commenters.csv","text/csv",use_container_width=True)
    with x2: st.download_button("↓　Download full discovery · JSON",json_bytes,"discovery_results.json","application/json",use_container_width=True)
    st.caption("Scores are semantic estimates. Indicators are evidence cues, not verified credentials. Missing fields remain blank. Data source, authenticity, authorisation and comment completeness are not independently verified.")

with st.expander("Responsible use & production integration"):
    st.markdown("""
- No LinkedIn login automation, scraping, CAPTCHA bypass or access-control circumvention is performed.
- The application processes uploaded JSON; it does not independently verify source, authenticity, authorisation or completeness.
- The app does not independently discover the five most recent LinkedIn posts or guarantee full comment pagination.
- Production live retrieval requires a permitted official API or licensed provider with documented access rights and pagination.
- Minimise personal data and define consent, retention and deletion rules before production use.
""")
