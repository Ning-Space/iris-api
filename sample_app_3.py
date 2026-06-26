import streamlit as st
import pandas as pd
import numpy as np

# --- Page Config ---
# Here is for wide layout
st.set_page_config(page_title="Sales Performance Dashboard", layout="wide")

# --- Sidebar Layout ---
st.sidebar.title("Dashboard Controls")

# Sidebar Filters
region = st.sidebar.selectbox("Select Region", ["All", "North", "South", "East", "West"])
year = st.sidebar.slider("Select Year: ", 2018, 2025, 2022)
show_summary = st.sidebar.checkbox("Show Summary Statistics", value=True)

# --- Simulated Data ---
np.random.seed(42)
data = pd.DataFrame({
    "Region": np.random.choice(["North", "South", "East", "West"], 200),
    "Year": np.random.choice(range(2018, 2026),200),
    "Sales": np.random.randint(1000,10000, 200),
    "Profit": np.random.randint(100, 2000, 200)
})

# Filter data based on sidebar selections
if region != "All":
    data = data[data["Region"] == region]
data = data[data["Year"] == year]

# --- Main Layout ---
st.title("Sales Performance Dashboard")
st.write(f"**Region:** {region} | **Year:** {year}")

# Create two columns
# put the columns side by side
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales Overview")
    st.bar_chart(data[["Sales"]])

with col2:
    st.subheader("Profit Overview")
    st.line_chart(data[["Profit"]])

# --- Optional Summary ---
if show_summary:
    st.subheader("### Summary Statistics")
    st.dataframe(data.describe())

# --- Footer ---
st.markdown("---")
st.markdown("Demo app for Streamlit Sidebar & Columns Layout")