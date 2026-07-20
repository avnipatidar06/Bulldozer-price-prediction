import streamlit as st
import pandas as pd
from datetime import datetime

from predict import predict_price, model_info, metadata

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Bulldozer Price Predictor",
    page_icon="🚜",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------

st.title("🚜 Bulldozer Price Prediction")

st.markdown("""
Predict the resale price of a bulldozer using a trained Machine Learning model.
""")
# -------------------------------
# Sidebar
# -------------------------------

st.sidebar.header("📊 Model Information")

st.sidebar.write(f"**Model:** {model_info['model_name']}")
st.sidebar.write(f"**Training Score:** {model_info['train_score']:.4f}")

st.sidebar.success("✅ Model Loaded Successfully")

st.sidebar.markdown("---")

st.sidebar.info("""
This application predicts the resale price of a bulldozer based on machine specifications and sale details.
""")
# -------------------------------
# User Input
# -------------------------------

st.header("📝 Enter Bulldozer Details")

col1, col2 = st.columns(2)

with col1:
    sale_date = st.date_input(
        "Sale Date",
        datetime.today()
    )

    year_made = st.number_input(
        "Year Made",
        min_value=1950,
        max_value=2035,
        value=2010
    )

    machine_hours = st.number_input(
        "Machine Hours",
        min_value=0,
        value=2500
    )

    product_size = st.selectbox(
    "Product Size",
    metadata["product_sizes"]
 )
with col2:
    enclosure = st.selectbox(
    "Enclosure",
    metadata["enclosures"]
  )

    product_group = st.selectbox(
    "Product Group",
    metadata["product_groups"]
 ) 

    state = st.selectbox(
    "State",
    metadata["states"]
 )

    ripper = st.selectbox(
    "Ripper",
    metadata["rippers"]
)
    # -------------------------------
# Predict Button
# -------------------------------

if st.button("🚜 Predict Price", use_container_width=True):

    user_data = {
        "saledate": pd.to_datetime(sale_date),
        "YearMade": year_made,
        "MachineHoursCurrentMeter": machine_hours,
        "ProductSize": product_size,
        "ProductGroupDesc": product_group,
        "Enclosure": enclosure,
        "state": state,
        "Ripper": ripper,
    }

    try:
        prediction = predict_price(user_data)

        st.success("Prediction completed successfully!")

        st.metric(
            label="Estimated Bulldozer Sale Price",
            value=f"${prediction:,.2f}"
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")