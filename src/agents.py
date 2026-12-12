"""Specialist agents for repeatable, auditable CSV analysis."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

class DataProfiler:
 def run(self,df):
  return {"rows":len(df),"columns":len(df.columns),"column_types":{k:str(v) for k,v in df.dtypes.items()},
          "missing":df.isna().sum().to_dict(),"duplicate_rows":int(df.duplicated().sum()),
          "numeric_summary":df.describe(include="number").round(3).to_dict()}

class Analyst:
 def run(self,df,question):
  result={"question":question,"insights":[]}
  numeric=df.select_dtypes(include="number").columns.tolist()
  categorical=df.select_dtypes(exclude="number").columns.tolist()
  if numeric:
   col=numeric[0]; result["insights"].append(f"{col}: mean={df[col].mean():.3f}, median={df[col].median():.3f}, min={df[col].min():.3f}, max={df[col].max():.3f}.")
  if categorical and numeric:
   group=categorical[0]; metric=numeric[0]
   grouped=df.groupby(group,dropna=False)[metric].agg(["count","mean","sum"]).sort_values("sum",ascending=False).head(10)
   result["group_column"]=group; result["metric_column"]=metric; result["group_summary"]=grouped.reset_index().to_dict(orient="records")
   if len(grouped): result["insights"].append(f"{group} with highest total {metric}: {grouped.index[0]}.")
  if len(numeric)>1:
   corr=df[numeric].corr(numeric_only=True)
   pairs=[]
   for i,c1 in enumerate(numeric):
    for c2 in numeric[i+1:]:
     v=corr.loc[c1,c2]
     if pd.notna(v): pairs.append((abs(float(v)),c1,c2,float(v)))
   if pairs:
    _,c1,c2,v=max(pairs); result["insights"].append(f"Strongest absolute pairwise correlation: {c1} and {c2} (r={v:.3f}); correlation does not imply causation.")
  return result

class VisualizationAgent:
 def run(self,df,analysis,outdir="artifacts"):
  Path(outdir).mkdir(exist_ok=True)
  numeric=df.select_dtypes(include="number").columns.tolist()
  paths=[]
  if numeric:
   col=numeric[0]; fig,ax=plt.subplots(); df[col].dropna().plot(kind="hist",bins=25,ax=ax,title=f"Distribution of {col}")
   path=f"{outdir}/distribution.png"; fig.savefig(path,bbox_inches="tight"); plt.close(fig); paths.append(path)
  if analysis.get("group_summary"):
   s=pd.DataFrame(analysis["group_summary"]); group=analysis["group_column"]; metric=analysis["metric_column"]
   fig,ax=plt.subplots(); s.plot(x=group,y="sum",kind="bar",legend=False,ax=ax,title=f"Total {metric} by {group}")
   path=f"{outdir}/group_summary.png"; fig.savefig(path,bbox_inches="tight"); plt.close(fig); paths.append(path)
  return paths

class ReportAgent:
 def run(self,profile,analysis,charts):
  lines=["# Automated Data Analysis Report","",f"- Rows: {profile['rows']}",f"- Columns: {profile['columns']}",f"- Duplicate rows: {profile['duplicate_rows']}","", "## Data quality"]
  missing={k:v for k,v in profile["missing"].items() if v}
  lines.append(f"- Columns with missing values: {missing or 'None detected'}")
  lines += ["","## Findings"]+([f"- {x}" for x in analysis["insights"]] or ["- No numeric findings available."])
  lines += ["","## Charts"]+[f"- {x}" for x in charts]
  lines += ["","## Limitations","These are descriptive observations from the supplied data. They do not establish causation or guarantee data representativeness."]
  return "\n".join(lines)
