import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Car Price Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Dataset
data = pd.read_csv("../car_price_dataset.csv")

st.title("📊 Car Price Prediction Dashboard")

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Cars", len(data))

with col2:
    st.metric("Average Price", f"₹ {int(data['Price'].mean())}")

with col3:
    st.metric("Maximum Price", f"₹ {int(data['Price'].max())}")

st.markdown("---")

# Scatter Plot
st.subheader("Price vs KM Driven")

fig1 = px.scatter(
    data,
    x="KM_Driven",
    y="Price",
    color="Engine",
    title="Car Price Analysis"
)

st.plotly_chart(fig1, use_container_width=True)

# Year Wise Price
st.subheader("Year Wise Price Trend")

fig2 = px.line(
    data,
    x="Year",
    y="Price",
    title="Price Trend"
)

st.plotly_chart(fig2, use_container_width=True)

# Dataset Preview
st.subheader("Dataset Preview")

st.dataframe(data.head(10))

# Summary
st.subheader("Dataset Statistics")

st.write(data.describe())
