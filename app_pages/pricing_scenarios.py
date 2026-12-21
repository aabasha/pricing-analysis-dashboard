import streamlit as strml
import pandas as pd

from services.data_processor import (
    get_processed_shipments,
    process_shipments
)
from services.pricing_engine import (
    calculate_profit_break_even_volume,
    comapare_pricing_scenario
)
from ui.charts import plot_profit_comparison, plot_revenue_comparison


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

if max_volume_decline is not None:

    if volume_adjustment > -max_volume_decline:
        strml.success(
            "The selected scenario maintains profit above the baseline."
        )

    elif volume_adjustment == -max_volume_decline:
        strml.warning(
            "The selected scenario is approximately at the break-even threshold."
        )

    else:
        strml.error(
            "The selected scenario reduces profit below the baseline."
        )

if "scenarios" not in strml.session_state:
    strml.session_state.scenarios = []

with strml.sidebar:
    strml.header("Scenario Builder")

    with strml.form("scenario_form"):

        scenario_name = strml.text_input(
            "Scenario Name",
            placeholder="e.g. Conservative"
        )

        price_adjustment = strml.slider(
            "Selling Price Adjustment (%)",
            min_value=-20,
            max_value=20,
            value=5,
            step=1
        )

        volume_adjustment = strml.slider(
            "Shipment Volume Adjustment (%)",
            min_value=-50,
            max_value=50,
            value=-10,
            step=1
        )

        submitted = strml.form_submit_button("Add Scenario")

    if submitted:
        if not scenario_name.strip():
            strml.error("Please enter a scenario name.")

        elif any(
            scenario["name"].lower() == scenario_name.strip().lower()
            for scenario in strml.session_state.scenarios
        ):
            strml.error("A scenario with this name already exists.")

        else:
            new_scenario = {
                "name": scenario_name.strip(),
                "price_adjustment": price_adjustment,
                "volume_adjustment": volume_adjustment
            }

            strml.session_state.scenarios.append(new_scenario)
            strml.success(
                f"Scenario '{scenario_name}' added successfully.")

        strml.divider()
        strml.subheader("Manage Scenarios")

        if strml.session_state.scenarios:
            scenario_to_delete = strml.selectbox(
                "Select Scenario to Remove",
                options=[
                    scenario["name"]
                    for scenario in strml.session_state.scenarios
                ]
            )

            if strml.button("Delete Scenario"):
                strml.session_state.scenarios = [
                    scenario
                    for scenario in strml.session_state.scenarios
                    if scenario["name"] != scenario_to_delete
                ]
                strml.rerun()
strml.divider()
strml.subheader("Saved Scenarios")

if strml.session_state.scenarios:

    scenarios_df = pd.DataFrame(
        strml.session_state.scenarios
    ).rename(columns={
        "name": "Scenario",
        "price_adjustment": "Price Adjustment (%)",
        "volume_adjustment": "Volume Adjustment (%)"
    })
    strml.dataframe(
        scenarios_df,
        width="stretch",
        hide_index=True
    )

else:
    strml.info("No scenarios have been created yet.")


strml.divider()
strml.subheader("Scenario Comparison")

if strml.session_state.scenarios:
    comparison_df = comapare_pricing_scenario(
        df,
        strml.session_state.scenarios
    )

    strml.dataframe(
        comparison_df,
        width="stretch",
        hide_index=True,
        column_config={
            "Scenario": strml.column_config.TextColumn("Scenario"),
            "Price Adjustment (%)": strml.column_config.NumberColumn(
                "Price Adjustment",
                format="%.1f%%"
            ),
            "Volume Adjustment (%)": strml.column_config.NumberColumn(
                "Volume Adjustment",
                format="%.1f%%"
            ),
            "Quantity": strml.column_config.NumberColumn(
                "Quantity",
                format="%d"
            ),
            "Revenue": strml.column_config.NumberColumn(
                "Revenue",
                format="$%.2f"
            ),
            "Cost": strml.column_config.NumberColumn(
                "Cost",
                format="$%.2f"
            ),
            "Profit": strml.column_config.NumberColumn(
                "Profit",
                format="$%.2f"
            ),
            "Profit Margin (%)": strml.column_config.NumberColumn(
                "Profit Margin",
                format="%.2f%%"
            )
        }
    )

    strml.subheader("Profit Comparison")

    chart_df = comparison_df[["Scenario", "Profit"]].copy()

    baseline_row = pd.DataFrame([{
        "Scenario": "Baseline",
        "Profit": baseline_profit
    }])

    chart_df = pd.concat(
        [baseline_row, chart_df],
        ignore_index=True
    )

    fig = plot_profit_comparison(chart_df)

    strml.plotly_chart(fig, width="stretch")

    revenue_chart_df = comparison_df[["Scenario", "Revenue"]].copy()

    baseline_revenue_row = pd.DataFrame([{
        "Scenario": "Baseline",
        "Revenue": baseline_revenue
    }])

    revenue_chart_df = pd.concat(
        [baseline_revenue_row, revenue_chart_df],
        ignore_index=True
    )

    strml.subheader("Revenue Comparison")

    revenue_fig = plot_revenue_comparison(revenue_chart_df)

    strml.plotly_chart(
        revenue_fig,
        width="stretch"
    )

else:
    strml.info("Create at least one scenario to compare results.")

# comparison_df = comapare_pricing_scenario(df, scenarios)

# strml.subheader("Scenario Comparison")
# strml.dataframe(
#     comparison_df,
#     width="stretch",
#     hide_index=True,
#     column_config={
#         "Scenario": strml.column_config.TextColumn("Scenario"),
#         "Price Adjustment (%)": strml.column_config.NumberColumn(
#             "Price Adjustment",
#             format="%.2f%%"
#         ),
#         "Volume Adjustment (%)": strml.column_config.NumberColumn(
#             "Volume Adjustment",
#             format="%.2f%%"
#         ),
#         "Quantity": strml.column_config.NumberColumn(
#             "Quantity",
#             format="%d"
#         ),
#         "Revenue": strml.column_config.NumberColumn(
#             "Revenue",
#             format="$%.2f"
#         ),
#         "Cost": strml.column_config.NumberColumn(
#             "Cost",
#             format="$%.2f"
#         ),
#         "Profit": strml.column_config.NumberColumn(
#             "Profit",
#             format="$%.2f"
#         ),
#         "Profit Margin (%)": strml.column_config.NumberColumn(
#             "Profit Margin",
#             format="%.2f%%"
#         )
#     }
# )
