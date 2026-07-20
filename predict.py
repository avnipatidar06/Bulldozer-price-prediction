import joblib
import pandas as pd
from pathlib import Path

from preprocessing import preprocess_data

# Load model and metadata
MODEL_DIR = Path("model")

model = joblib.load(MODEL_DIR / "bulldozer_price_model.pkl")
feature_names = joblib.load(MODEL_DIR / "feature_names.pkl")
model_info = joblib.load(MODEL_DIR / "model_info.pkl")
metadata = joblib.load(MODEL_DIR / "metadata.pkl")


def predict_price(user_data):
    """
    Predict bulldozer sale price from user input.
    """

    # Convert dictionary to DataFrame
    input_df = pd.DataFrame([user_data])

    # Apply the same preprocessing used during training
    input_df = preprocess_data(input_df)

    # Add any missing columns expected by the model
    for col in feature_names:
        if col not in input_df.columns:
            input_df[col] = 0

    # Ensure the column order matches training
    input_df = input_df[feature_names]

    prediction = model.predict(input_df)[0]

    return prediction