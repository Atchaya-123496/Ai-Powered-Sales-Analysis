

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="AI-Powered Sales Analysis",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).parent

st.title("📊 AI-Powered Sales Analysis")
st.caption("Sales Analysis and Prediction using Python and Machine Learning")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(BASE_DIR / "data" / "Superstore_UTF8.csv")

df = load_data()

st.success("Dataset loaded successfully!")

# KPI Calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

# KPI Cards
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Quantity", f"{total_quantity:,}")

# Dataset Preview
st.subheader("Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)
