import pandas


def calculate_pricing_scenario(
        df: pandas,
        price_adjustment: float,
        volume_adjustment: int) -> pandas:

    scenario_df = df.copy()

    scenario_df["adjusted_quantity"] = (
        scenario_df["quantity"]
        * (1 + volume_adjustment / 100)
    ).round()

    # Calculate adjusted selling price
    scenario_df["adjusted_price"] = (
        scenario_df["selling_price"]
        * (1 + price_adjustment / 100)
    )

    # Calculate projected revenue

    scenario_df["projected_revenue"] = (
        scenario_df["adjusted_price"]
        * scenario_df["adjusted_quantity"]
    )

    # Calculate projected cost
    scenario_df["projected_cost"] = (
        scenario_df["cost"]
        * scenario_df["adjusted_quantity"]
    )

    # Calculate projected profit
    scenario_df["projected_profit"] = (
        scenario_df["projected_revenue"]
        - scenario_df["projected_cost"]
    )

    return scenario_df


def calculate_profit_break_even_volume(
        df: pandas,
        price_adjustment: float) -> float | None:

    # Current total profit
    current_profit = df["total_profit"].sum()

    # Calculate profit after price adjustment
    # assuming shipment volume remains unchanged
    adjusted_price = (
        df["selling_price"]
        * (1 + price_adjustment / 100)
    )

    projected_profit = (
        (adjusted_price - df["cost"])
        * df["quantity"]
    ).sum()

    # No meaningfull positive-profit baseline
    if current_profit <= 0:
        return None

    # Price adjustment doesn't improve profit
    if projected_profit <= current_profit:
        return None

    # Avoid invalid calculations
    if projected_profit <= 0:
        return None

    # Calculate the volume factor needed
    # to return to current profit
    volume_factor = current_profit / projected_profit

    # Convert volume factor into percentage decline
    volume_decline = (1 - volume_factor) * 100

    return volume_decline


def comapare_pricing_scenario(df, scenarios):
    results = []

    for scenario in scenarios:
        scenario_name = scenario["name"]
        price_adjustment = scenario["price_adjustment"]
        volume_adjustment = scenario["volume_adjustment"]

        scenario_df = calculate_pricing_scenario(
            df,
            price_adjustment,
            volume_adjustment
        )

        revenue = scenario_df["projected_revenue"].sum()
        cost = scenario_df["projected_cost"].sum()
        profit = scenario_df["projected_profit"].sum()
        quantity = scenario_df["adjusted_quantity"].sum()

        margin = (
            profit / revenue * 100
            if revenue > 0 else None
        )

        results.append({
            "Scenario": scenario_name,
            "Price Adjustment (%)": price_adjustment,
            "Volume Adjustment (%)": volume_adjustment,
            "Quantity": quantity,
            "Revenue": revenue,
            "Cost": cost,
            "Profit": profit,
            "Profit Margin (%)": margin
        })

    return pandas.DataFrame(results)
