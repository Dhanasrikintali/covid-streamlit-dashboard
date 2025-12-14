import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def load_data():
    return pd.read_csv("../datasets/raw/country_sales.csv")

df = load_data()

st.title("🌍 Global COVID Map")

metric = st.selectbox(
    "Select Metric",
    ["Confirmed", "Deaths", "Recovered", "Active"]
)

fig = px.choropleth(
    df,
    locations="Country/Region",
    locationmode="country names",
    color=metric,
    hover_name="Country/Region",
    title=f"Global {metric} Distribution",
    color_continuous_scale="Reds"
)

st.plotly_chart(fig, use_container_width=True)
