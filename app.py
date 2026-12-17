
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="AI-Powered Sales Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI-Powered Sales Analysis")
st.write("Sales Analysis and Prediction using Python and Machine Learning")

@st.cache_data
def load_data():
    file_path = Path(__file__).parent / "data" / "Superstore_UTF8.csv"
    return pd.read_csv(file_path)

sales = load_data()

st.success("Dataset loaded successfully!")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Records", f"{sales.shape[0]:,}")

with col2:
    st.metric("Total Columns", sales.shape[1])

st.subheader("Dataset Preview")
st.dataframe(sales.head(10), use_container_width=True)

st.subheader("Dataset Information")
st.write("Rows:", sales.shape[0])
st.write("Columns:", sales.shape[1])
