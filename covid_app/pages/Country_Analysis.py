import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def load_data():
    return pd.read_csv("../datasets/raw/country_sales.csv")

df = load_data()

st.title("🔎 Country Analysis")

country = st.selectbox(
    "Select Country",
    df["Country/Region"].unique()
)

row = df[df["Country/Region"] == country].iloc[0]

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Confirmed", f"{row['Confirmed']:,}")
col2.metric("Deaths", f"{row['Deaths']:,}")
col3.metric("Recovered", f"{row['Recovered']:,}")

# Weekly Change
st.subheader("📈 Weekly Change")

change_df = pd.DataFrame({
    "Metric": ["Confirmed", "Deaths", "Recovered"],
    "Change": [
        row["1 week change"],
        row["New deaths"],
        row["New recovered"]
    ]
})

fig = px.bar(
    change_df,
    x="Metric",
    y="Change",
    title="1 Week Change Metrics"
)

st.plotly_chart(fig, use_container_width=True)

# Rates
st.subheader("📊 Rates")

st.write(f"Deaths per 100 cases: **{row['Deaths / 100 Cases']}**")
st.write(f"Recovered per 100 cases: **{row['Recovered / 100 Cases']}**")
