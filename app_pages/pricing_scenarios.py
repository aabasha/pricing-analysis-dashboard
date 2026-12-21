import streamlit as strml

from services.data_processor import (
    get_processed_shipments,
    process_shipments
)
from services.pricing_engine import calculate_profit_break_even_volume

strml.title("Pricing Scenarios")
strml.subheader("Pricing Performance Analysis")

# Load shipment data
df = get_processed_shipments()

# Calculate baseline metrics
baseline_revenue = df["total_revenue"].sum()
baseline_cost = df["total_cost"].sum()
baseline_profit = df["total_profit"].sum()

baseline_margin = (
    baseline_profit / baseline_revenue * 100
    if baseline_revenue != 0
    else 0
)

# Display baseline KPIs
strml.subheader("Current Baseline Performance")

col1, col2, col3, col4 = strml.columns(4)

col1.metric("Revenue", f"${baseline_revenue:,.2f}")
col2.metric("Cost", f"${baseline_cost:,.2f}")
col3.metric("Profit", f"${baseline_profit:,.2f}")
col4.metric("Profit Margin", f"{baseline_margin:.2f}%")


strml.divider()
strml.subheader("Pricing Scenario Configuration")

price_adjustment = strml.slider(
    "Selling Price Adjustment (%)",
    min_value=-20,
    max_value=20,
    value=0,
    step=1
)

volume_adjustment = strml.slider(
    "Shipment Volume Adjustment (%)",
    min_value=-50,
    max_value=50,
    value=0,
    step=1
)
# Calculate scenario results
adjusted_df = df.copy()

adjusted_df["selling_price"] = (
    adjusted_df["selling_price"]
    * (1 + price_adjustment / 100)
)

adjusted_df["quantity"] = (
    adjusted_df["quantity"]
    * (1 + volume_adjustment / 100)
).round().astype(int)


adjusted_df = process_shipments(adjusted_df)


scenario_revenue = adjusted_df["total_revenue"].sum()
scenario_cost = adjusted_df["total_cost"].sum()
scenario_profit = adjusted_df["total_profit"].sum()

scenario_margin = (
    scenario_profit / scenario_revenue * 100
    if scenario_revenue != 0
    else 0
)

baseline_quantity = df["quantity"].sum()
scenario_quantity = adjusted_df["quantity"].sum()

strml.divider()
strml.subheader("Scenario Results")

col1, col2, col3, col4, col5 = strml.columns(5)

col1.metric(
    "Scenario Revenue",
    f"${scenario_revenue:,.2f}",
    delta=f"${scenario_revenue - baseline_revenue:,.2f}"
)

col2.metric(
    "Scenario Cost",
    f"${scenario_cost:,.2f}",
    delta=f"${scenario_cost - baseline_cost:,.2f}"
)

col3.metric(
    "Scenario Profit",
    f"${scenario_profit:,.2f}",
    delta=f"${scenario_profit - baseline_profit:,.2f}"
)

col4.metric(
    "Profit Margin",
    f"{scenario_margin:.2f}%",
    delta=f"{scenario_margin - baseline_margin:.2f}%"
)
col5.metric(
    "Total Quantity",
    f"{scenario_quantity:,}",
    delta=f"{scenario_quantity - baseline_quantity:+,}"
)
# Break-even volume analysis
strml.divider()
strml.subheader("Break-Even Volume Analysis")

max_volume_decline = calculate_profit_break_even_volume(
    df,
    price_adjustment
)

if max_volume_decline is not None:
    strml.metric(
        "Maximum Tolerable Volume Decline",
        f"{max_volume_decline:.2f}%"
    )
else:
    strml.info(
        "The current price adjustment does not improve baseline profit."
    )
