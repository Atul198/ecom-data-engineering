import sys
from pathlib import Path

# add project root to python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from src.db_connection import engine

def data_quality_checks():
    nulls = pd.read_sql("""
    SELECT COUNT(*) AS null_revenue
    FROM dwh.order_revenue
    WHERE revenue_brl IS NULL
    """, engine)

    negatives = pd.read_sql("""
    select count(*) as negative_revenue
    from dwh.order_revenue
    where revenue_brl <0
    """, engine)

    if nulls.iloc[0,0] > 0 or negatives.iloc[0,0] > 0:
        raise ValueError("❌ Data quality check failed")

    print("✅ Data quality checks passed")



if __name__ == "__main__":
    data_quality_checks()