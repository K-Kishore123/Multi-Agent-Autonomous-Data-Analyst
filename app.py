"""Upload a CSV and run the supervisor-led analytics workflow."""
import pandas as pd,streamlit as st
from src.run import Supervisor
st.set_page_config(page_title="Multi-Agent Data Analyst",page_icon="🤖")
st.title("Multi-Agent Autonomous Data Analyst")
st.write("Upload a CSV. Specialist agents profile, analyze, visualize and summarize it.")
file=st.file_uploader("CSV file",type=["csv"]); question=st.text_input("Analysis question","Summarize key patterns in this dataset")
if file and st.button("Run analysis"):
 try:
  df=pd.read_csv(file); profile,analysis,charts,report=Supervisor().run(df,question)
  st.subheader("Data profile"); st.json(profile)
  st.subheader("Findings")
  for item in analysis["insights"]: st.write("• "+item)
  for path in charts: st.image(path)
  st.subheader("Report"); st.markdown(report)
  st.download_button("Download report",report,file_name="analysis_report.md")
 except Exception as e: st.error(str(e))
st.caption("Exploratory analytics only. Review results before making decisions.")
