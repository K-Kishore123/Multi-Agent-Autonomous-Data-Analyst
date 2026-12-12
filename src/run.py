"""Supervisor orchestrates specialist data-analysis agents."""
import argparse
from pathlib import Path
import pandas as pd
from src.agents import DataProfiler,Analyst,VisualizationAgent,ReportAgent

class Supervisor:
 def __init__(self):
  self.profiler=DataProfiler(); self.analyst=Analyst(); self.visualizer=VisualizationAgent(); self.reporter=ReportAgent()
 def run(self,df,question):
  if df.empty: raise ValueError("The supplied CSV has no rows.")
  profile=self.profiler.run(df)
  analysis=self.analyst.run(df,question)
  charts=self.visualizer.run(df,analysis)
  report=self.reporter.run(profile,analysis,charts)
  Path("reports").mkdir(exist_ok=True); Path("reports/analysis_report.md").write_text(report,encoding="utf-8")
  return profile,analysis,charts,report

def main():
 p=argparse.ArgumentParser(); p.add_argument("--data",default="data/sample_sales.csv"); p.add_argument("--question",default="Summarize this dataset"); a=p.parse_args()
 df=pd.read_csv(a.data); profile,analysis,charts,report=Supervisor().run(df,a.question)
 print(report); print("\nCharts:",charts); print("\nSaved reports/analysis_report.md")
if __name__=="__main__": main()
