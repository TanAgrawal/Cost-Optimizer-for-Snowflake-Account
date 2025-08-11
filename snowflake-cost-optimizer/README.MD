# ❄️ Snowflake Cost Optimizer

A Streamlit dashboard that connects to Snowflake via Snowpark and visualizes cost-related metrics. It helps teams monitor warehouse usage, query performance, storage trends, and Snowpipe ingestion to optimize Snowflake spend.

## Features

- Organization-wide credit and currency usage overview
- Warehouse cost breakdown and idle time analysis
- Query insights: top costly queries, peak hours, failed executions
- Storage analytics: time travel, failsafe, unused tables
- Materialized view refresh and hit rate tracking
- Snowpipe ingestion metrics
- Task monitoring and error logs
- Custom SQL query executor with CSV export
- CRON-based job scheduling UI

## Installation

```bash
git clone https://github.com/Tan/snowflake-cost-optimizer.git
cd snowflake-cost-optimizer
pip install -r requirements.txt

## Usage
streamlit run cost_optimizer_for_snowflake.py

