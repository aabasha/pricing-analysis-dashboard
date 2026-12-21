import streamlit as strmlt

from services.resources import load_shipments
from services.data_processor import process_shipments
from ui.charts import create_revenue_chart, create_profit_chart, create_profit_margin_chart

strmlt.title("Pricing Analysis Dashboard")
strmlt.subheader("Business Performance Overview")

# Load and process shipment data
df = load_shipments()
df = process_shipments(df)

# Calculate overall KPIs
total_revenue = df["total_revenue"].sum()
total_cost = df["total_cost"].sum()
total_profit = df["total_profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0
    else 0
)

# Display KPIs
col1, col2, col3, col4 = strmlt.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Cost", f"${total_cost:,.2f}")
col3.metric("Total Profit", f"${total_profit:,.2f}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

# Country-level performance
strmlt.divider()
strmlt.subheader("Performance by Country")

country_performance = (
    df.groupby("country")
    .agg(
        total_revenue=("total_revenue", "sum"),
        total_cost=("total_cost", "sum"),
        total_profit=("total_profit", "sum"),
        total_quantity=("quantity", "sum")
    )
    .reset_index()
)

# Calculate aggregated profit margin
country_performance["profit_margin"] = (
    country_performance["total_profit"]
    / country_performance["total_revenue"]
) * 100

# Display results
strmlt.dataframe(
    country_performance,
    width="stretch",
    hide_index=True,
    column_config={
        "country": strmlt.column_config.TextColumn("Country"),
        "total_revenue": strmlt.column_config.NumberColumn("Revenue", format="$%.2f"),
        "total_cost": strmlt.column_config.NumberColumn("Cost", format="$%.2f"),
        "total_profit": strmlt.column_config.NumberColumn("Profit", format="$%.2f"),
        "total_quantity": strmlt.column_config.NumberColumn("Shipments Quantity", format="%d"),
        "profit_margin": strmlt.column_config.NumberColumn("Profit Margin", format="%.2f%%"),
    }
)

# Financial Performance Analysis
strmlt.divider()
strmlt.subheader("Financial Performance Analysis")

col1, col2 = strmlt.columns(2)

with col1:
    revenue_chart = create_revenue_chart(country_performance)

    strmlt.plotly_chart(
        revenue_chart,
        width="stretch"
    )

with col2:
    profit_chart = create_profit_chart(country_performance)

    strmlt.plotly_chart(
        profit_chart,
        width="stretch"
    )

# profit Margin Analysis
strmlt.divider()
strmlt.subheader("Profitability Efficiency")

margin_chart = create_profit_margin_chart(country_performance)

strmlt.plotly_chart(
    margin_chart,
    width="stretch"
)
