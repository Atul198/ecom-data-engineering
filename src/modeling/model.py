import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix
)


# PATHS
FEATURE_PATH = "./tables/features/model_features.parquet"
REPORT_DIR = "./tables/reports"
os.makedirs(REPORT_DIR, exist_ok=True)

# LOAD DATA
df = pd.read_parquet(FEATURE_PATH)

# DATA QUALITY REPORT (RQ1)
dq_report = pd.DataFrame({
    "column": df.columns,
    "missing_values": df.isna().sum(),
    "missing_percent": (df.isna().sum() / len(df)) * 100,
    "dtype": df.dtypes.astype(str)
})

dq_report.to_excel(
    f"{REPORT_DIR}/RQ1_Table_1_Data_Quality_Report.xlsx",
    index=False
)

# TRAIN / TEST SPLIT
X = df.drop("is_delayed", axis=1)
y = df["is_delayed"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# SCALING
preprocessor = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

# MODELS
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )
}

performance = []
confusion_outputs = {}

# TRAIN & EVALUATE
for name, model in models.items():

    model.fit(X_train_processed, y_train)

    y_pred = model.predict(X_test_processed)
    y_prob = model.predict_proba(X_test_processed)[:, 1]    

    performance.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(y_test, y_pred),
        "Recall": recall_score(y_test, y_pred),
        "F1_Score": f1_score(y_test, y_pred),
        "ROC_AUC": roc_auc_score(y_test, y_prob)
    })

    confusion_outputs[name] = confusion_matrix(y_test, y_pred)

# MODEL PERFORMANCE TABLE (RQ2)
performance_df = pd.DataFrame(performance)
performance_df.to_excel(
    f"{REPORT_DIR}/RQ2_Table_3_Model_Performance.xlsx",
    index=False
)

# CONFUSION MATRICES (RQ2)
pd.DataFrame(
    confusion_outputs["Logistic Regression"],
    columns=["Pred_No", "Pred_Yes"],
    index=["Actual_No", "Actual_Yes"]
).to_excel(
    f"{REPORT_DIR}/RQ2_Table_4_LR_Confusion_Matrix.xlsx"
)

pd.DataFrame(
    confusion_outputs["Random Forest"],
    columns=["Pred_No", "Pred_Yes"],
    index=["Actual_No", "Actual_Yes"]
).to_excel(
    f"{REPORT_DIR}/RQ2_Table_5_RF_Confusion_Matrix.xlsx"
)

print("✅ Model training completed")
print("📊 Reports saved in tables/reports/")
