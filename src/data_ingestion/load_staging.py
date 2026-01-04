import sys
from pathlib import Path

# add project root to python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from src.db_connection import engine


def load_to_staging():
    # database table names (NO df_ prefix)
    tables = ["customers", "orders", "orderitems", "payments", "products"]

    for table in tables:
        for split in ["train", "test"]:
            # CSV file HAS df_ prefix
            csv_file = f"df_{table}.csv"
            path = PROJECT_ROOT / "data" / split / csv_file

            if not path.exists():
                print(f"⚠️ File not found: {path}")
                continue

            df = pd.read_csv(path)
            df["data_split"] = split

            # insert into table WITHOUT df_ prefix
            df.to_sql(
                table,
                engine,
                schema="staging",
                if_exists="append",
                index=False,
                method="multi"
            )

            print(f"✅ df_{table}.csv ({split}) → staging.{table} loaded")


if __name__ == "__main__":
    load_to_staging()
