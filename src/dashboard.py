import streamlit as st
from src.data_loader import load_data
from src.visualizations import plot_actuals


st.set_page_config(page_title="Inflation Nowcasting Dashboard", layout="wide")

st.title("Inflation Nowcasting Dashboard")
st.write("Upload a CSV file containing columns: date, value")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = load_data(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    if "date" in df.columns and "value" in df.columns:
        fig = plot_actuals(df)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("CSV must contain 'date' and 'value' columns.")