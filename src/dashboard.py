import streamlit as st
from data_loader import load_data
from visualizations import plot_actuals


st.set_page_config(page_title="Inflation Nowcasting Dashboard", layout="wide")

st.title("Inflation Nowcasting Dashboard")
st.write("Displaying cleaned data from data/processed/cleaned_sample.csv")

df = load_data("data/processed/cleaned_sample.csv")

st.subheader("Data Preview")
st.dataframe(df.head())

if "date" in df.columns and "value" in df.columns:
    fig = plot_actuals(df)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.error("CSV must contain 'date' and 'value' columns.")