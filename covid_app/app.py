import streamlit as st

st.set_page_config(
    page_title="COVID Analytics Dashboard",
    layout="wide"
)

st.title("📊 COVID-19 Analytics Dashboard")
st.markdown(
"""
This dashboard provides **country-level COVID-19 insights** including:
- Total cases, deaths, recoveries
- Week-over-week trends
- Regional and global analysis
"""
)

st.info("Use the sidebar to navigate between pages.")
