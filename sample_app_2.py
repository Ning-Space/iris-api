import streamlit as st
import pandas as pd

st.title("Sales Dashboard")

uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("### Data Preview")
    st.dataframe(df.head())

    column = st.selectbox("Select a column to visualize", df.columns)

    st.bar_chart(df[column].value_counts(), x_label=column, y_label="Count")

else:
    st.warning("Please upload a CSV file to visualize the data.")