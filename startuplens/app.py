import streamlit as st
import sys
import os
sys.path.insert(0,'src')

from dotenv import load_dotenv
load_dotenv()

from startuplens.crew import startuplens_crew

st.set_page_config(page_title="StartupLens", page_icon="🔍", layout="centered")

st.title("🔍 StartupLens")
st.subheader("AI-Powered Competitor Research Agent")
st.markdown("Enter your startup idea and let the agents do the research.")

idea = st.text_area("Your Startup Idea", placeholder="e.g. a platform that helps remote teams manage async communication", height=120)

if st.button("🚀 Run Research", use_container_width=True):
    if not idea.strip():
        st.warning("Please enter a startup idea first!")
    else:
        with st.spinner("Agents are researching... this may take a few minutes ⏳"):
            try:
                result = startuplens_crew.kickoff(inputs={"idea": idea})
                st.success("Research Complete!")
                st.markdown("## 📄 Report")
                st.markdown(result.raw)
                if os.path.exists("report.md"):
                    with open("report.md", "r") as f:
                        report = f.read()
                    st.download_button("📥 Download Report", report, file_name="startup_report.md")
            except Exception as e:
                st.error(f"Something went wrong: {e}")