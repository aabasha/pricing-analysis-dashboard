import pandas as pnds
import pytest


from services.pricing_engine import (
    calculate_pricing_scenario,
    calculate_profit_break_even_volume,
    comapre_pricing_scenario
)


@pytest.fixture
def sample_data():

    df = pnds.DataFrame({
        "selling_price": [20],
        "cost": [12],
        "quantity": [100],
        "total_profit": [800]
    })
    return df


def test_calculate_pricing_scenario(sample_data):

    result = calculate_pricing_scenario(
        sample_data,
        price_adjustment=5,
        volume_adjustment=-10
    )

    assert result["adjusted_price"].iloc[0] == 21
    assert result["adjusted_quantity"].iloc[0] == 90
    assert result["projected_revenue"].iloc[0] == 1890
    assert result["projected_cost"].iloc[0] == 1080
    assert result["projected_profit"].iloc[0] == 810


def test_calculate_profit_break_even_volume(sample_data):

    result = calculate_profit_break_even_volume(
        sample_data,
        price_adjustment=5
    )

    assert result == pytest.approx(11.1111, rel=1e-4)


def test_compare_pricing_scenario(sample_data):

    scenarios = [
        {
            "name": "Baseline",
            "price_adjustment": 0,
            "volume_adjustment": 0
        },
        {
            "name": "Conservative",
            "price_adjustment": 5,
            "volume_adjustment": -10
        },
        {
            "name": "Optimistic",
            "price_adjustment": 5,
            "volume_adjustment": 0
        },
    ]

    result = comapre_pricing_scenario(
        sample_data,
        scenarios
    )

    assert isinstance(result, pnds.DataFrame)

    assert len(result) == 3

    assert result["Scenario"].tolist() == [
        "Baseline",
        "Conservative",
        "Optimistic"
    ]


def test_break_even_volume_with_zero_current_profit(sample_data):
    df = sample_data.copy()
    df["total_profit"] = 0

    result = calculate_profit_break_even_volume(
        df,
        price_adjustment=5
    )

    assert result is None


def test_break_even_volume_with_negative_current_profit(sample_data):

    df = sample_data.copy()
    df["total_profit"] = -100

    result = calculate_profit_break_even_volume(
        df,
        price_adjustment=5
    )

    assert result is None


def test_break_even_volume_when_projected_profit_is_lower(sample_data):

    df = sample_data.copy()

    result = calculate_profit_break_even_volume(
        df,
        price_adjustment=-5
    )

    assert result is None
