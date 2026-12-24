"""The web page (user interface)."""
import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Type a topic. The agent searches the web and writes a report.")


def get_api_key() -> str:
    """Read the key from Streamlit secrets, or ask the user for it."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return st.sidebar.text_input("Groq API key", type="password")


api_key = get_api_key()
topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Generate report", type="primary"):
    if not api_key:
        st.error("Add your Groq API key first.")
    elif not topic.strip():
        st.warning("Enter a research topic first.")
    else:
        with st.spinner("Researching... this can take a minute."):
            try:
                report, sources = run_research(topic.strip(), api_key)
                # Saved so the report stays on screen after clicking Download
                st.session_state.result = (report, sources)
            except Exception as error:
                st.session_state.pop("result", None)
                if "rate" in str(error).lower() and "limit" in str(error).lower():
                    st.error("Groq's free limit was reached. Wait a minute and try again.")
                else:
                    st.error(f"Something went wrong: {error}")

if "result" in st.session_state:
    report, sources = st.session_state.result
    if not sources:
        st.warning("Web search returned nothing, so don't rely on this report. Try again later.")
    st.markdown(report)
    st.download_button("Download report", report, "research_report.md", "text/markdown")
    if sources:
        with st.expander("All links found by the search"):
            for link in sources:
                st.write(link)
