import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")
st.subheader("Simple Data Dashboard")

# Display text
st.write("This is a simple Streamlit app for demonstration purposes.")

# Create a sample DataFrame
data = pd.DataFrame({
    'A': np.random.rand(100),
    'B': np.random.rand(100),
})

# Display dataframe
st.write("### Data Preview")
st.dataframe(data.head())

# Add chart
st.line_chart(data)