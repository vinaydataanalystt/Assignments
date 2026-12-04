"""
Train Linear Regression Model for Old & New Laptop Price Prediction.
Run with: python train_model.py
Outputs: models/laptop_price_model.pkl and prints R2, MAE, RMSE metrics.
"""

import json
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "laptops_dataset.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "laptop_price_model.pkl")
METRICS_PATH = os.path.join(MODEL_DIR, "metrics.json")


def train_and_save():
    df = pd.read_csv(DATA_PATH)
    X = df.drop(columns=["Price_INR"])
    y = df["Price_INR"]

    cat_cols = ["Brand", "Condition", "Processor", "GPU"]
    num_cols = ["RAM_GB", "Storage_GB", "Screen_Size", "Age_Years"]

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ])

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression()),
    ])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    metrics = {
        "r2_score": round(float(r2_score(y_test, y_pred)), 4),
        "mae_inr": round(float(mean_absolute_error(y_test, y_pred)), 2),
        "rmse_inr": round(float(np.sqrt(mean_squared_error(y_test, y_pred))), 2),
        "train_rows": len(X_train),
        "test_rows": len(X_test),
    }

    os.makedirs(MODEL_DIR, exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(pipeline, f)
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print("Model trained and saved to:", MODEL_PATH)
    print("Evaluation Metrics:", json.dumps(metrics, indent=2))
    return pipeline, metrics


if __name__ == "__main__":
    train_and_save()
