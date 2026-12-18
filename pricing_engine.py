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

    # Avoid invalid calculations
    if projected_profit <= 0:
        return None

    # Calculate the volume factor needed
    # to return to current profit
    volume_factor = current_profit / projected_profit

    # Convert volume factor into percentage decline
    volume_decline = (1 - volume_factor) * 100

    return volume_decline
