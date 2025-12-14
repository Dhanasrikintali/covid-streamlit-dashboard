import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def load_data():
    return pd.read_csv("../datasets/raw/country_sales.csv")

df = load_data()

st.title("📌 Overview")

# Sidebar Filters
regions = st.sidebar.multiselect(
    "Select WHO Region",
    options=df["WHO Region"].unique(),
    default=df["WHO Region"].unique()
)

df = df[df["WHO Region"].isin(regions)]

# KPI Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Confirmed", f"{df['Confirmed'].sum():,}")
col2.metric("Total Deaths", f"{df['Deaths'].sum():,}")
col3.metric("Total Recovered", f"{df['Recovered'].sum():,}")

# Top 10 Countries by Confirmed
fig = px.bar(
    df.sort_values("Confirmed", ascending=False).head(10),
    x="Country/Region",
    y="Confirmed",
    title="Top 10 Countries by Confirmed Cases"
)
st.plotly_chart(fig, use_container_width=True)
