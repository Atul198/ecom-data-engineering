import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2] 
sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy import text
from src.db_connection import engine
import pandas as pd

def staging_to_raw():
    with engine.begin() as conn:
        conn.execute(text("""
        INSERT INTO raw.orders
        SELECT
            order_id,
            customer_id,
            LOWER(order_status),
            order_purchase_timestamp::timestamp,
            order_delivered_timestamp::timestamp,
            order_approved_at::timestamp,
            order_estimated_delivery_date::date,
            data_split
        FROM staging.orders
        WHERE order_id IS NOT NULL;
        """))

        conn.execute(text("""
        INSERT INTO raw.orderitems
        SELECT
            order_id,
            product_id,
            seller_id,
            price::numeric,
            shipping_charges::numeric,
            data_split
        FROM staging.orderitems;
        """))

        conn.execute(text("""
        INSERT INTO raw.customers
        SELECT
            customer_id,
            customer_zip_code_prefix::int,
            customer_city,
            customer_state,
            data_split
        FROM staging.customers;
        """))

        conn.execute(text("""
        INSERT INTO raw.payments
        SELECT
            order_id,
            payment_sequential::int,
            payment_type,
            payment_installments::int,
            payment_value::numeric,
            data_split
        FROM staging.payments;  
        """))

        conn.execute(text("""
        INSERT INTO raw.products
        SELECT
            product_id,
            product_category_name,
            (product_weight_g::numeric)::int,
            (product_length_cm::numeric)::int,
            (product_height_cm::numeric)::int,
            (product_width_cm::numeric)::int,
            data_split
        FROM staging.products;
        """))


def cleaned_data():
    # ORDER-LEVEL DATA
    orders_df = pd.read_sql("""
        SELECT
            p.order_id,
            p.payment_sequential,
            p.payment_type,
            p.payment_installments,
            p.payment_value,

            o.order_status,
            o.order_purchase_timestamp,
            o.order_approved_at,
            o.order_delivered_timestamp,
            o.order_estimated_delivery_date,

            c.customer_id,
            c.customer_zip_code_prefix,
            c.customer_city,
            c.customer_state
        FROM raw.payments p
        JOIN raw.orders o 
            ON p.order_id = o.order_id
        JOIN raw.customers c 
            ON c.customer_id = o.customer_id
    """, engine)

    # ORDER × PRODUCT DATA
    order_items_df = pd.read_sql("""
        SELECT
            oi.order_id,
            oi.product_id,
            oi.seller_id,
            oi.price,
            oi.shipping_charges,

            p.product_category_name,
            p.product_weight_g,
            p.product_length_cm,
            p.product_height_cm,
            p.product_width_cm
        FROM raw.orderitems oi
        JOIN raw.products p
            ON oi.product_id = p.product_id
    """, engine)

    return orders_df, order_items_df



if __name__ == '__main__':
    staging_to_raw()
    cleaned_data()
