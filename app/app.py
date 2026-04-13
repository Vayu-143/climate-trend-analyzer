import streamlit as st
import pandas as pd

st.title("🌍 Climate Trend Analyzer Dashboard")

df = pd.read_csv("data/raw/climate_data.csv")

st.subheader("Dataset Preview")
st.write(df.head())

st.subheader("Temperature Trend")
st.line_chart(df['temperature'])

st.subheader("Rainfall Trend")
st.line_chart(df['rainfall'])