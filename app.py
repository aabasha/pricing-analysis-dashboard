import streamlit
import pandas


streamlit.set_page_config(

    page_title="Pricing Analysis Dashboard",
    page_icon="📊",
    layout="wide",
)

# Load shipment data
df = pandas.read_csv("data/shipments.csv")

# Calculate business metrics
df["profit"] = df["selling_price"] - df["cost"]

df["profit_margin"] = (
    df["profit"] / df["selling_price"]
) * 100

# Calculate overall KPIs
total_revenue = df["selling_price"].sum()
total_cost = df["cost"].sum()
total_profit = df["profit"].sum()

overall_profit_margin = (
    total_profit / total_revenue
) * 100

# Dashboard title
streamlit.title("Pricing Analysis Dashboard")

streamlit.write("Shipment performance and pricing overview")

streamlit.divider()

# Buisness KPIs
streamlit.subheader("Business Overview")

col1, col2, col3, col4 = streamlit.columns(4)

col1.metric(
    "Total Cost",
    f"${total_cost:,.2f}"
)

col2.metric(
    "Totol Revenue",
    f"${total_revenue:.2f}"
)

col3.metric(
    "Total Profit",
    f"${total_profit:.2f}"
)

col4.metric(
    "Profit Margin",
    f"{overall_profit_margin:.2f}%"
)

streamlit.divider()

# Shipment Data
streamlit.subheader("Shipment Details")

streamlit.dataframe(
    df,
    use_container_width=True
)
