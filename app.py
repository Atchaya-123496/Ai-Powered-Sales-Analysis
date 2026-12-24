

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="AI-Powered Sales Analysis",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).parent

DATA_PATH = BASE_DIR / "data" / "Superstore_UTF8.csv"
MODEL_PATH = BASE_DIR / "models" / "sales_prediction_model.pkl"


# -------------------------------
# PROFESSIONAL UI STYLING
# -------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F3F6FA;
    color: #1E293B;
}

/* Main Content Spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main Title */
h1 {
    color: #123B66 !important;
    font-weight: 750 !important;
    letter-spacing: -0.5px;
}

/* Section Headings */
h2, h3 {
    color: #123B66 !important;
    font-weight: 650 !important;
}

/* Paragraph Text */
.stApp p {
    color: #475569;
    font-size: 15px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #123B66;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {
    color: white !important;
}

/* Sidebar Navigation */
[data-testid="stSidebar"] label {
    color: white !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 8px rgba(18, 59, 102, 0.06);
}

/* Metric Labels */
[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-weight: 600;
}

/* Metric Values */
[data-testid="stMetricValue"] {
    color: #123B66 !important;
    font-weight: 750;
}

/* Buttons */
.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background-color: #2589E8;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

/* Button Hover */
.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #123B66;
    color: white;
    border: none;
}

/* Input Fields */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px;
}

/* Charts and Dataframes */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border-radius: 10px;
    overflow: hidden;
}

/* Form Container */
[data-testid="stForm"] {
    background-color: #FFFFFF;
    padding: 22px;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #DCE4EE !important;
}

/* Success Messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("📊 Sales Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Dataset Preview",
        "Sales Analysis",
        "AI Sales Prediction",
        "About Project"
    ]
)

st.sidebar.info("AI-Powered Sales Analysis")


# -------------------------------
# LOAD DATASET
# -------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


try:
    df = load_data()
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )
    df["Year"] = df["Order Date"].dt.year

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


# -------------------------------
# LOAD MACHINE LEARNING MODEL
# -------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()


# -------------------------------
# PROJECT TITLE
# -------------------------------

st.title("📊 AI-Powered Sales Analysis")

st.write(
    "Sales Analysis and Prediction using Python and Machine Learning"
)


# -------------------------------
# BUSINESS OVERVIEW
# -------------------------------

if page == "Overview":

    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        total_sales = df["Sales"].sum()
        st.metric("Total Sales", f"${total_sales:,.2f}")

    with col2:
        total_profit = df["Profit"].sum()
        st.metric("Total Profit", f"${total_profit:,.2f}")

    with col3:
        total_orders = df["Order ID"].nunique()
        st.metric("Total Orders", f"{total_orders:,}")

    with col4:
        total_quantity = df["Quantity"].sum()
        st.metric("Total Quantity", f"{total_quantity:,}")


# -------------------------------
# DATASET PREVIEW
# -------------------------------

elif page == "Dataset Preview":

    st.header("📋 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Records", f"{df.shape[0]:,}")

    with col2:
        st.metric("Total Columns", df.shape[1])


# -------------------------------
# SALES ANALYSIS
# -------------------------------

elif page == "Sales Analysis":

    # MONTHLY SALES TREND

    st.divider()
    st.header("📈 Monthly Sales Trend")

    monthly_sales = (
        df.dropna(subset=["Order Date"])
        .assign(
            Month=lambda x: x["Order Date"].dt.to_period("M").astype(str)
        )
        .groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    st.line_chart(
        monthly_sales,
        x="Month",
        y="Sales",
        x_label="Month",
        y_label="Total Sales"
    )


    # CATEGORY-WISE SALES ANALYSIS

    st.divider()
    st.header("📊 Category-wise Sales Analysis")

    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    st.bar_chart(
        category_sales,
        x="Category",
        y="Sales",
        x_label="Product Category",
        y_label="Total Sales"
    )


    # REGION-WISE SALES ANALYSIS

    st.divider()
    st.header("🌎 Region-wise Sales Analysis")

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    st.bar_chart(
        region_sales,
        x="Region",
        y="Sales",
        x_label="Region",
        y_label="Total Sales"
    )


    # CATEGORY-WISE PROFIT ANALYSIS

    st.divider()
    st.header("💰 Category-wise Profit Analysis")

    category_profit = (
        df.groupby("Category")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    st.bar_chart(
        category_profit,
        x="Category",
        y="Profit",
        x_label="Product Category",
        y_label="Total Profit"
    )


    # YEAR FILTER

    st.divider()
    st.header("📅 Filter Sales by Year")

    selected_year = st.selectbox(
        "Select Year",
        sorted(df["Year"].dropna().unique())
    )

    filtered_df = df[df["Year"] == selected_year]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Selected Year Sales",
            f"${filtered_df['Sales'].sum():,.2f}"
        )

    with col2:
        st.metric(
            "Selected Year Profit",
            f"${filtered_df['Profit'].sum():,.2f}"
        )


    # MONTHLY SALES FOR SELECTED YEAR

    st.subheader(f"Monthly Sales Trend - {selected_year}")

    yearly_monthly_sales = (
        filtered_df.groupby(
            filtered_df["Order Date"].dt.month
        )["Sales"]
        .sum()
        .reset_index()
    )

    yearly_monthly_sales.columns = ["Month", "Sales"]

    st.line_chart(
        yearly_monthly_sales,
        x="Month",
        y="Sales",
        x_label="Month",
        y_label="Total Sales"
    )


    # CATEGORY FILTER

    st.divider()
    st.header("📦 Filter Sales by Category")

    selected_category = st.selectbox(
        "Select Category",
        sorted(df["Category"].dropna().unique())
    )

    category_filtered_df = df[
        df["Category"] == selected_category
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Category Sales",
            f"${category_filtered_df['Sales'].sum():,.2f}"
        )

    with col2:
        st.metric(
            "Category Profit",
            f"${category_filtered_df['Profit'].sum():,.2f}"
        )


    # REGION FILTER

    st.divider()
    st.header("🌎 Filter Sales by Region")

    selected_region = st.selectbox(
        "Select Region",
        sorted(df["Region"].dropna().unique())
    )

    region_filtered_df = df[
        df["Region"] == selected_region
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Region Sales",
            f"${region_filtered_df['Sales'].sum():,.2f}"
        )

    with col2:
        st.metric(
            "Region Profit",
            f"${region_filtered_df['Profit'].sum():,.2f}"
        )


    # DOWNLOAD FILTERED DATA

    st.divider()
    st.subheader("📥 Download Region Data")

    csv_data = region_filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name=f"{selected_region}_Sales_Data.csv",
        mime="text/csv"
    )


# -------------------------------
# AI SALES PREDICTION
# -------------------------------

elif page == "AI Sales Prediction":

    st.divider()
    st.header("🤖 AI Sales Prediction")

    st.write(
        "Enter the details below to predict monthly sales "
        "using the trained Linear Regression model."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            year = st.number_input(
                "Year",
                min_value=2014,
                max_value=2035,
                value=2018,
                step=1
            )

            month_number = st.selectbox(
                "Month",
                options=list(range(1, 13)),
                format_func=lambda x: pd.Timestamp(
                    month=x,
                    day=1,
                    year=2024
                ).strftime("%B")
            )

            lag_1 = st.number_input(
                "Previous Month Sales (Lag_1)",
                min_value=0.0,
                value=50000.0,
                step=1000.0
            )

        with col2:

            lag_2 = st.number_input(
                "Sales 2 Months Before (Lag_2)",
                min_value=0.0,
                value=48000.0,
                step=1000.0
            )

            lag_3 = st.number_input(
                "Sales 3 Months Before (Lag_3)",
                min_value=0.0,
                value=45000.0,
                step=1000.0
            )

        predict_button = st.form_submit_button(
            "Predict Sales"
        )


    # PREDICTION OUTPUT

    if predict_button:

        input_data = pd.DataFrame(
            [[year, month_number, lag_1, lag_2, lag_3]],
            columns=[
                "Year",
                "Month_Number",
                "Lag_1",
                "Lag_2",
                "Lag_3"
            ]
        )

        try:
            prediction = model.predict(input_data)[0]

            st.subheader("Prediction Result")

            st.metric(
                label="Predicted Monthly Sales",
                value=f"${prediction:,.2f}"
            )

            st.success(
                "Sales prediction generated successfully!"
            )

        except Exception as e:
            st.error(f"Prediction error: {e}")


# -------------------------------
# ABOUT PROJECT
# -------------------------------

elif page == "About Project":

    st.divider()
    st.header("ℹ️ About This Project")

    st.write("""
    This AI-Powered Sales Analysis project analyzes Superstore sales data
    and provides business insights through interactive visualizations.

    It also uses Machine Learning to predict future sales.

    **Technologies Used:**
    - Python
    - Pandas
    - Streamlit
    - Scikit-learn
    - Linear Regression
    - MySQL
    - Power BI

    **Dataset:** Superstore Sales Dataset

    **Developer:** Data Analytics Portfolio Project
    """)


# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "AI-Powered Sales Analysis | Python | Machine Learning | Streamlit"
)
