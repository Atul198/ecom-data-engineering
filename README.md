# Data Engineering Project 

# 🛒 E-Commerce Data Engineering ETL Pipeline

## 📌 Project Overview
This project implements an **end-to-end Data Engineering ETL pipeline** for an e-commerce dataset using **PostgreSQL, Python, and Apache Airflow**.  
The pipeline ingests raw CSV data, performs cleaning and transformations, builds a Data Warehouse (DWH), tracks metadata & lineage, and runs automated data quality checks.

The project follows **industry-standard data engineering practices** including:
- Layered schema design (staging → raw → dwh)
- Metadata catalog & column-level lineage
- Automated orchestration using Airflow
- Modular and scalable Python codebase

---

## 🏗️ Architecture Overview

```text
CSV Files (Kaggle)
        ↓
Staging Schema (Text Columns)
        ↓
Raw Schema (Cleaned & Typed)
        ↓
DWH Schema (Business Metrics)
        ↓
Analytics & Reporting


## Tech Stack
- Python
- PostgreSQL
- SQL
- Airflow
- pandas
- sqlalchemy
- psycopg2-binary
- apache-airflow
- matplotlib
- seaborn
- ipykernel
- scikit-learn
- openpyxl
- pyarrow
- Pandas

## Project Structure

Ecommerce order dataset
├────── dwh/     # Airflow Dags
├────── src/     # Core Data
|        ├─ data_injestion
|        ├─ data_cleaning
|        ├─ feature_engineering
|        ├─ modeling
|        ├─ evaluation
|
├────── data/    # Dataset
├────── figures/ # Auto-generated figures 
├────── tables/  # Auto-generated tables
├────── requirements.txt
├────── README.md