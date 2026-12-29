"""Streamlit interface. Run with: streamlit run app.py"""
import re
import time

import streamlit as st

from agent import research

st.set_page_config(page_title="Research Desk", page_icon=":material/menu_book:", layout="centered")

st.markdown("""
<style>
.hero {background:#1B2559; color:#fff; padding:2.2rem 2rem; border-radius:6px 6px 28px 6px;
       border-bottom:6px solid #FFD84D; margin-bottom:1.5rem;}
.hero h1 {color:#fff; font-size:2.6rem; margin:0; padding:0;}
.hero p {color:#D9DEF7; margin:.6rem 0 0; font-size:1.05rem;}
.block-container {padding-top:4rem;}
@media (max-width:600px) {.hero h1 {font-size:2rem;} .hero {padding:1.5rem 1.2rem;}}
</style>
<div class="hero">
  <h1>Research Desk</h1>
  <p>Give it a topic. It searches the web, reads the results and writes you a sourced report.</p>
</div>
""", unsafe_allow_html=True)

DEPTHS = {"Quick": (400, 2), "Standard": (800, 4), "Deep": (1400, 6)}
CACHE_SECONDS = 6 * 60 * 60


@st.cache_resource
def report_cache() -> dict:
    """Shared by all visitors, so repeat topics cost no quota."""
    return {}


def app_key() -> str:
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return ""


with st.sidebar:
    st.header("Settings")
    depth = st.radio("Report depth", list(DEPTHS), index=1,
                     captions=["About 400 words", "About 800 words", "About 1,400 words"])
    own_key = st.text_input("Your Gemini API key (optional)", type="password",
                            help="Use your own free quota if the shared one runs out.")
    st.link_button("Get a free key", "https://aistudio.google.com/apikey", width="stretch")

EXAMPLES = ["Solid-state batteries in 2026", "How cities are adapting to extreme heat",
            "AI tools in primary schools"]


def use_example():
    if st.session_state.example:
        st.session_state.topic = st.session_state.example


topic = st.text_area("What should I research?", key="topic", max_chars=300,
                     placeholder="For example: the health effects of four-day work weeks")
st.pills("Or start with an example", EXAMPLES, key="example", on_change=use_example)

if st.button("Write report", type="primary", icon=":material/edit_note:", width="stretch"):
    topic = topic.strip()
    key = own_key.strip() or app_key()
    cache_id = (topic.lower(), depth)
    saved = report_cache().get(cache_id)

    if len(topic) < 5:
        st.warning("Type a topic of at least 5 characters.")
    elif saved and time.time() - saved["time"] < CACHE_SECONDS:
        st.session_state.result = saved
    elif not key:
        st.error("No API key found. Paste one in the sidebar.")
    else:
        with st.status("Starting research. This can take a few minutes.", expanded=True) as status:
            try:
                report, sources, model = research(topic, *DEPTHS[depth], key, status.write)
            except Exception as error:
                status.update(label="The report couldn't be written", state="error")
                if "api key" in str(error).lower() or "api_key" in str(error).lower():
                    st.error("Gemini rejected the API key. Check it and try again.")
                else:
                    st.error(str(error)[:400])
            else:
                report = re.sub(r"^```(?:markdown)?\s*|\s*```$", "", report.strip())
                saved = {"topic": topic, "report": report, "sources": sources,
                         "model": model, "time": time.time()}
                report_cache()[cache_id] = saved
                st.session_state.result = saved
                status.update(label="Report ready", state="complete", expanded=False)

result = st.session_state.get("result")
if result:
    st.divider()
    st.caption(f"Written by {result['model']}. AI can be wrong, so check important facts.")
    report_tab, source_tab = st.tabs(["Report", f"Sources searched ({len(result['sources'])})"])
    with report_tab:
        with st.container(border=True):
            st.markdown(result["report"])
        name = re.sub(r"[^a-z0-9]+", "-", result["topic"].lower()).strip("-")[:40] or "report"
        st.download_button("Download report", result["report"], f"{name}.md",
                           "text/markdown", icon=":material/download:", on_click="ignore")
    with source_tab:
        for url, title in result["sources"].items():
            st.link_button(title[:90], url, width="stretch")
else:
    st.info("Your report will appear here. You can download it when it's ready.")
