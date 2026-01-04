import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2] 
sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy import text
from src.db_connection import engine
import pandas as pd
from src.data_cleaning.staging_to_raw import cleaned_data


import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PATH SETUP
EDA_DIR = "./figures/"
FEATURE_DIR = "./tables/features"

os.makedirs(EDA_DIR, exist_ok=True)
os.makedirs(FEATURE_DIR, exist_ok=True)

orders_df, order_items_df = cleaned_data()

df_merged = pd.merge(orders_df, order_items_df, how="inner", on=['order_id'])

# LOAD DATA
# df_merged should already exist
df = df_merged.copy()


# BASIC EDA
print("Shape:", df.shape)
print("\nMissing Values:\n", df.isna().sum())
print("\nDescribe:\n", df.describe())

# 1. ORDER STATUS DISTRIBUTION
plt.figure()
df["order_status"].value_counts().plot(kind="bar")
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(f"{EDA_DIR}/order_status_distribution.pdf")
plt.close()


# 2. PAYMENT TYPE DISTRIBUTION

plt.figure()
df["payment_type"].value_counts().plot(kind="bar")
plt.title("Payment Type Distribution")
plt.xlabel("Payment Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(f"{EDA_DIR}/payment_type_distribution.pdf")
plt.close()


# 3. PAYMENT VALUE DISTRIBUTION
plt.figure()
df["payment_value"].plot(kind="hist", bins=50)
plt.title("Payment Value Distribution")
plt.xlabel("Payment Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(f"{EDA_DIR}/payment_value_distribution.pdf")
plt.close()


# 4. PRICE vs SHIPPING CHARGES
plt.figure()
plt.scatter(df["price"], df["shipping_charges"], alpha=0.3)
plt.title("Price vs Shipping Charges")
plt.xlabel("Price")
plt.ylabel("Shipping Charges")
plt.tight_layout()
plt.savefig(f"{EDA_DIR}/price_vs_shipping.pdf")
plt.close()


# 5. PRODUCT CATEGORY COUNT (TOP 15)
plt.figure()
df["product_category_name"].value_counts().head(15).plot(kind="bar")
plt.title("Top 15 Product Categories")
plt.xlabel("Category")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(f"{EDA_DIR}/top_product_categories.pdf")
plt.close()
