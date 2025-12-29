# Automated Customer Analytics & KPI Monitoring Platform

## Overview
This project implements an end-to-end customer analytics and KPI monitoring platform using Python and Tableau. It mirrors a real-world analytics engineering workflow where raw customer data is transformed into analytics-ready datasets and executive dashboards through automated processing.

The platform enables near real-time visibility into customer churn, revenue exposure, and key business KPIs by combining automated ETL, scheduled execution, and interactive visualization.

---

## Business Problem
Customer churn has a direct impact on revenue and long-term growth. Business stakeholders require timely and reliable insights into:
- How many customers are churning
- Which customer segments are most at risk
- How much revenue is exposed due to churn
- How churn varies by contract type and customer tenure

This project addresses these needs by automating data preparation and delivering an executive-level dashboard designed for decision-making.

---

## Architecture
Raw CSV (Telco Customer Churn Dataset)
→ Python ETL (Pandas)
→ Analytics Dataset + KPI Summary
→ Scheduled Execution (cron)
→ Tableau Dashboard (Auto-refresh)

---

## Key Features
- Automated Python ETL pipeline for data cleaning and enrichment
- Business KPI computation including churn rate, ARPU, and revenue at risk
- Customer segmentation by value and tenure
- Scheduled pipeline execution using cron
- Tableau dashboard built with stable, container-based layout
- Near real-time refresh indicator using a last refresh timestamp

---

## KPIs Tracked
- Churn Rate
- Total Customers
- Average Revenue Per User (ARPU)
- Revenue at Risk
- Customer Value Segments
- Tenure Buckets

---

## Dataset
- Source: Telco Customer Churn Dataset (Kaggle)
- Records: 7,043 customers
- Features include customer demographics, subscribed services, contract details, billing information, and churn status

---

## Project Structure
customer-analytics-pipeline/
├── data/
│   ├── raw/
│   │   └── customer_churn_raw.csv
│   └── processed/
│       ├── churn_analytics.csv
│       ├── kpi_summary.csv
│       └── last_refresh.csv
├── etl/
│   └── churn_etl.py
├── automation/
│   └── run_pipeline.sh
├── logs/
│   └── pipeline_logs.log
├── powerbi_tableau/
│   └── churn_dashboard.twbx
└── README.md

---

## ETL Logic
The Python ETL pipeline performs the following steps:
- Data type normalization and missing value handling
- Creation of a churn flag for analytical use
- Generation of tenure buckets
- Customer value segmentation based on revenue contribution
- Revenue at risk calculation
- Aggregation of KPIs for executive reporting

The pipeline outputs analytics-ready CSV files that are directly consumed by Tableau.

---

## Automation
The pipeline is executed on a schedule using cron. Each run:
- Processes the latest data
- Writes updated analytics and KPI summary outputs
- Generates logs for traceability
- Updates a last refresh timestamp used by the dashboard to indicate data freshness

Tableau automatically reflects new data upon refresh.

---

## Dashboard Highlights
- Executive KPI overview with a stable, professional layout
- Churn analysis by customer value segment, contract type, and tenure
- Revenue at risk visualization to highlight financial exposure
- Clean, container-based Tableau design
- Near real-time refresh indicator

---

## Tech Stack
- Python (Pandas)
- Shell scripting
- Cron (scheduler)
- Tableau
- Git and GitHub

---

## Outcome
This project demonstrates a senior-level analytics engineering workflow that combines automated ETL, KPI modeling, and executive visualization. It showcases the ability to design scalable analytics pipelines and deliver business-ready insights through interactive dashboards.

---

## Author
Rohith Kantamaneni  
Data Analytics & Analytics Engineering
