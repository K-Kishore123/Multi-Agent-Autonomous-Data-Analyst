# Multi-Agent Autonomous Data Analyst

A multi-agent analytics workflow that accepts a CSV and coordinates specialist agents to profile data, calculate statistical summaries, identify potential data-quality issues, and produce a report with charts. A supervisor plans and runs each specialist in a controlled sequence.

## Run
```bash
pip install -r requirements.txt
python -m src.run --data data/sample_sales.csv --question "Summarize sales by region"
streamlit run app.py
```
Use your own CSV with numeric and categorical columns. The included sample data is synthetic and for smoke testing only.

## Agents
- Supervisor: validates the request and selects the analysis steps.
- Data Profiler: schema, missing values, duplicates and descriptive statistics.
- Analyst: computes group summaries and correlations where meaningful.
- Visualization Agent: creates charts for numerical/grouped results.
- Report Agent: assembles findings, caveats and artifacts.

## Guardrails
The system analyzes uploaded tabular data only; it does not execute arbitrary SQL or Python from user prompts. Treat generated insights as exploratory, not causal conclusions. Inspect data quality and chart labels before sharing reports.
