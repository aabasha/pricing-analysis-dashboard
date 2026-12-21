import streamlit as strml

from services.data_processor import get_processed_shipments


strml.title("Shipment Analysis")
strml.subheader("Detailed Shipment Performance")

# Load processed shipment data
df = get_processed_shipments()

# Country filter
countries = ["All Countries"] + sorted(df["country"].unique().tolist())

selected_country = strml.selectbox(
    "Select Country",
    options=countries
)
# Weight range filter
min_weight = float(df["weight"].min())
max_weight = float(df["weight"].max())

selected_weight = strml.slider(
    "Shipment Weight Range (kg)",
    min_value=min_weight,
    max_value=max_weight,
    value=(min_weight, max_weight)
)

if selected_country != "All Countries":
    filtered_df = df[df["country"] == selected_country]
else:
    filtered_df = df

# Calculate filtered shipment KPIs
total_shipments = len(filtered_df)
total_revenue = filtered_df["total_revenue"].sum()
total_profit = filtered_df["total_profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0
    else 0
)
filtered_df = filtered_df[
    (filtered_df["weight"] >= selected_weight[0])
    & (filtered_df["weight"] <= selected_weight[1])
]
strml.divider()
strml.subheader("Shipment Performance")

col1, col2, col3, col4 = strml.columns(4)

col1.metric("Total Shipments", total_shipments)
col2.metric("Revenue", f"${total_revenue:,.2f}")
col3.metric("Profit", f"${total_profit:,.2f}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

# Display shipment records
strml.divider()

strml.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)
