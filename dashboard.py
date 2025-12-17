import streamlit as st
import plotly.express as px
from mock_data import get_mock_data
from matcher import match_products

st.set_page_config(page_title="Bread Price Comparison", layout="wide")

st.title("Quick Commerce Bread Price Comparison")

# Load data
data = get_mock_data()
df = match_products(data)

#  All Products 
st.subheader("All Products")
st.dataframe(df)


st.subheader("Compare Prices for a Bread")

selected_bread = st.selectbox(
    "Select a bread product",
    df["name"].unique()
)

filtered_df = df[df["name"] == selected_bread]

#Chart 
fig = px.bar(
    filtered_df,
    x="platform",
    y="price",
    color="platform",
    title=f"Price comparison for {selected_bread}",
)

st.plotly_chart(fig, use_container_width=True)

#  Best Deals
st.subheader("Best Deals")
st.dataframe(df[df["best_deal"] == True])
