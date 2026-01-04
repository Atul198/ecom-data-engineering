import sys
from pathlib import Path

# add project root to python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy import text
from src.db_connection import engine

def build_dwh():
    with engine.begin() as conn:
        conn.execute(text("""
        INSERT INTO dwh.order_revenue
        SELECT
            o.order_id,
            o.order_purchase_timestamp::date AS order_date,
            SUM(oi.price + oi.shipping_charges) AS revenue_brl
        FROM raw.orders as o
        JOIN raw.orderitems as oi
            ON o.order_id = oi.order_id
        GROUP BY o.order_id, order_date;
        """))

        conn.execute(text("""
        INSERT INTO dwh.sales_kpi_daily
        SELECT
            order_date,
            SUM(revenue_brl) AS total_sales_brl,
            COUNT(DISTINCT order_id) AS total_orders
        FROM dwh.order_revenue
        GROUP BY order_date;
        """))





if __name__ == "__main__":
        build_dwh()

