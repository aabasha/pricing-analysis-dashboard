import streamlit as strml

from services.data_processor import get_processed_shipments


strml.title("Shipment Analysis")
strml.subheader("Detailed Shipment Performance")

# Load processed shipment data
df = get_processed_shipments()

# Country filter
countries = ["All Countries"] + sorted(df["country"].unique().tolist())

strml.sidebar.header("Shipment Filters")
selected_country = strml.sidebar.selectbox(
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

# Profitability status filter
statuses = ["All"] + sorted(
    filtered_df["profitability_status"].unique().tolist()
)

selected_status = strml.selectbox(
    "Profitability Status",
    options=statuses
)

if selected_status != "All":
    filtered_df = filtered_df[
        filtered_df["profitability_status"] == selected_status
    ]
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
    use_container_width=True,
    hide_index=True,
    column_config={
        "shipment_id": strml.column_config.TextColumn("Shipment ID"),
        "country": strml.column_config.TextColumn("Country"),
        "country_code": strml.column_config.TextColumn("Country Code"),

        "weight": strml.column_config.NumberColumn(
            "Weight (kg)",
            format="%.2f"
        ),

        "cost": strml.column_config.NumberColumn(
            "Unit Cost",
            format="$%.2f"
        ),

        "selling_price": strml.column_config.NumberColumn(
            "Selling Price",
            format="$%.2f"
        ),

        "quantity": strml.column_config.NumberColumn(
            "Quantity",
            format="%d"
        ),

        "total_revenue": strml.column_config.NumberColumn(
            "Total Revenue",
            format="$%.2f"
        ),

        "total_cost": strml.column_config.NumberColumn(
            "Total Cost",
            format="$%.2f"
        ),

        "total_profit": strml.column_config.NumberColumn(
            "Total Profit",
            format="$%.2f"
        ),

        "profit_margin": strml.column_config.NumberColumn(
            "Profit Margin",
            format="%.2f%%"
        ),

        "profitability_status": strml.column_config.TextColumn(
            "Profitability Status"
        )
    }
)
