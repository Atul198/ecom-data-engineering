import os
import sys
from pathlib import Path
from sqlalchemy import text
from src.db_connection import engine
import pandas as pd
from src.data_cleaning.staging_to_raw import cleaned_data
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[2] 
sys.path.insert(0, str(PROJECT_ROOT))
# PATHS
FEATURE_DIR = "./tables/features"
os.makedirs(FEATURE_DIR, exist_ok=True)

# LOAD DATA
orders_df, order_items_df = cleaned_data()

df_merged = pd.merge(orders_df, order_items_df, how="inner", on=['order_id'])

# LOAD DATA
df = df_merged.copy()

print("Columns available:\n", df.columns)


# ENSURE DATETIME COLUMNS
datetime_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_timestamp"
]

for col in datetime_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")

# DATE-TIME FEATURES
df["order_hour"] = df["order_purchase_timestamp"].dt.hour
df["order_day"] = df["order_purchase_timestamp"].dt.day
df["order_month"] = df["order_purchase_timestamp"].dt.month
df["order_weekday"] = df["order_purchase_timestamp"].dt.weekday


# DELIVERY FEATURES (FIXED)

df["delivery_days"] = (
    df["order_delivered_timestamp"] -
    df["order_purchase_timestamp"]
).dt.days

df["estimated_delivery_days"] = (
    pd.to_datetime(df["order_estimated_delivery_date"], errors="coerce") -
    df["order_purchase_timestamp"]
).dt.days

df["delivery_delay"] = (
    df["delivery_days"] - df["estimated_delivery_days"]
)

# PAYMENT FEATURES
df["payment_installments"] = df["payment_installments"].replace(0, 1)

df["avg_payment_per_installment"] = (
    df["payment_value"] / df["payment_installments"]
)


# PRODUCT VOLUME
df["product_volume_cm3"] = (
    df["product_length_cm"] *
    df["product_height_cm"] *
    df["product_width_cm"]
)

# TARGET VARIABLE
df["is_delayed"] = (df["delivery_delay"] > 0).astype(int)

# HANDLE MISSING VALUES
df.fillna({
    "delivery_days": df["delivery_days"].median(),
    "estimated_delivery_days": df["estimated_delivery_days"].median(),
    "delivery_delay": 0,
    "product_volume_cm3": df["product_volume_cm3"].median(),
    "avg_payment_per_installment": 0
}, inplace=True)


# FINAL FEATURE SET

final_features = [
    "payment_value",
    "payment_installments",
    "avg_payment_per_installment",
    "price",
    "shipping_charges",
    "product_weight_g",
    "product_volume_cm3",
    "order_hour",
    "order_day",
    "order_month",
    "order_weekday",
    "delivery_days",
    "estimated_delivery_days",
    "delivery_delay",
    "is_delayed"
]

df_features = df[final_features]

# SAVE FEATURES
df_features.to_parquet(
    f"{FEATURE_DIR}/model_features.parquet",
    index=False
)

print("✅ Feature engineering completed successfully")
print("📦 Saved to tables/features/model_features.parquet")
