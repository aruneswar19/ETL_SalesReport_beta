import streamlit as st
import pandas as pd

st.title("📈 Simple ETL Dashboard")

# Step 1: Extract - Upload CSV
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Raw Data")
    st.write(df)

    # Step 2: Transform - Clean and process
    st.subheader("Data Cleaning")
    if st.checkbox("Drop rows with missing values"):
        df = df.dropna()
        st.success("Missing values dropped.")

    # Optional: Select columns to analyze
    selected_cols = st.multiselect("Select columns to analyze", df.columns.tolist(), default=df.columns.tolist())
    df = df[selected_cols]

    # Step 3: Load - Display summary and charts
    st.subheader("Summary Statistics")
    st.write(df.describe())

    st.subheader("Visualizations")
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    if numeric_cols:
        chart_col = st.selectbox("Select column for histogram", numeric_cols)
        st.bar_chart(df[chart_col].value_counts())
    else:
        st.warning("No numeric columns available for charting.")
else:
    st.info("Please upload a CSV file to begin.")
