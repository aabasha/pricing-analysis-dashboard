import pandas as pd
import streamlit as strmlit
from database.repository import get_all_shipments

from services.resources import get_database_engine

from services.data_processor import process_shipments
from services.pricing_engine import (calculate_pricing_scenario,
                                     calculate_profit_break_even_volume,
                                     comapare_pricing_scenario
                                     )

# Page Configuration
# ------------------------------------

strmlit.set_page_config(
    page_title="Pricing Analysis Dashboard",
    page_icon="📊",
    layout="wide",
)


strmlit.title("Pricing Analysis Dashboard")

strmlit.write("Shipment performance and pricing overview")

strmlit.divider()

# ------------------------------------
# load and Process Data
# ------------------------------------
engine = get_database_engine()
df = get_all_shipments(engine)
df = process_shipments(df)


# ------------------------------------
# Country Filter
# ------------------------------------

countries = ["All"] + sorted(df["country"].unique().tolist())

selected_country = strmlit.selectbox(
    "Select Country",
    countries
)

if selected_country != "All":
    filtered_df = df[df["country"] == selected_country]
else:
    filtered_df = df.copy()


# ------------------------------------
# Business Metrics
# ------------------------------------

total_revenue = filtered_df["total_revenue"].sum()
total_cost = filtered_df["total_cost"].sum()
total_profit = filtered_df["total_profit"].sum()
total_quantity = filtered_df["quantity"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

strmlit.subheader("Buisness Overview")

col1, col2, col3, col4, col5 = strmlit.columns(5)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total cost", f"${total_cost:,.2f}")
col3.metric("Totla profit", f"${total_profit:,.2f}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")
col5.metric("Total Shipments", f"{total_quantity:,}")

strmlit.divider()

# ------------------------------------
# Shipment Details
# ------------------------------------

strmlit.subheader("Shipment Details")

strmlit.dataframe(
    filtered_df,
    width="stretch"
)

strmlit.divider()

# ------------------------------------
# Country Performance
# ------------------------------------

strmlit.subheader("Country Performance")

country_analysis = (
    filtered_df.groupby("country")
    .agg(
        total_revenue=("total_revenue", "sum"),
        total_cost=("total_cost", "sum"),
        total_profit=("total_profit", "sum"),
        total_quantity=("quantity", "sum")
    )
    .reset_index()
)

country_analysis["profit_margin"] = (
    country_analysis["total_profit"]
    / country_analysis["total_revenue"]
) * 100

col1, col2 = strmlit.columns(2)
with col1:
    strmlit.write("Revenue by Country")
    strmlit.bar_chart(
        country_analysis,
        x="country",
        y="total_revenue"
    )

with col2:
    strmlit.write("Profit by Country")
    strmlit.bar_chart(
        country_analysis,
        x="country",
        y="total_profit"
    )

strmlit.divider()

# ------------------------------------
# Pricing Scenario
# ------------------------------------

strmlit.subheader("Pricing Scenario")

price_adjustment = strmlit.slider(
    "Selling Price Adjustment (%)",
    min_value=-20,
    max_value=20,
    value=5,
    step=1
)

quantity_adjustemnt = strmlit.slider(
    "Shipment Volume Adjustemnt (%)",
    min_value=-30,
    max_value=30,
    value=0,
    step=1
)
scenario_df = calculate_pricing_scenario(
    filtered_df,
    price_adjustment,
    quantity_adjustemnt
)

break_even_volume = calculate_profit_break_even_volume(
    filtered_df,
    price_adjustment
)

# ------------------------------------
# Current Performance
# ------------------------------------

current_revenue = filtered_df["total_revenue"].sum()
current_profit = filtered_df["total_profit"].sum()

# ------------------------------------
# Projected Perfomance
# ------------------------------------

projected_revenue = scenario_df["projected_revenue"].sum()
projected_profit = scenario_df["projected_profit"].sum()
projected_quantity = scenario_df["adjusted_quantity"].sum()

projected_margin = (
    projected_profit / projected_revenue * 100
    if projected_revenue > 0 else None
)

strmlit.subheader("Scenario Results")

col1, col2, col3, col4, col5, col6 = strmlit.columns(6)

col1.metric(
    "Current Revenue",
    f"${current_revenue:,.2f}"
)

col2.metric(
    "Projected Revenue",
    f"${projected_revenue:,.2f}",
    delta=f"{projected_revenue - current_revenue:,.2f}"
)

col3.metric(
    "Projected Profit",
    f"${projected_profit:,.2f}",
    delta=f"{projected_profit - current_profit:,.2f}"
)

col4.metric(
    "Projected Profit Margin",
    f"{projected_margin:.2f}%"
)

col5.metric(
    "Projected Shipments",
    f"{projected_quantity:,.0f}"
)

col6.metric(
    "Profit Break-even Volume Decline",
    f"{break_even_volume:.2f}%"
    if break_even_volume is not None
    else "N/A"
)


# ------------------------------------
# Pricing Scenario Comparison
# ------------------------------------

strmlit.divider()

strmlit.subheader("Pricing Scenario Comparison")

scenarios = [
    {
        "name": "Baseline",
        "price_adjustment": 0,
        "volume_adjustment": 0
    },
    {
        "name": "Conservation",
        "price_adjustment": 5,
        "volume_adjustment": -10
    },
    {
        "name": "Moderate",
        "price_adjustment": 5,
        "volume_adjustment": -5
    },
    {
        "name": "Optimistic",
        "price_adjustment": 5,
        "volume_adjustment": 0
    }
]

comparison_df = comapare_pricing_scenario(
    filtered_df,
    scenarios
)

strmlit.dataframe(
    comparison_df,
    width="stretch",
    hide_index=True
)
