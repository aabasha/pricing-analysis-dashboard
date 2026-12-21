import pandas
from services.resources import load_shipments
# df = pandas.read_csv("data/shipments.csv")


def get_processed_shipments():
    df = load_shipments()
    return process_shipments(df)


def process_shipments(df: pandas) -> pandas:
    df = df.copy()
    # Claculate financial values
    df["total_revenue"] = df["selling_price"] * df["quantity"]

    df["total_cost"] = df["cost"] * df["quantity"]

    df["total_profit"] = df["total_revenue"] - df["total_cost"]

    # Calculating the profit margin
    df["profit_margin"] = (
        df["total_profit"] / df["total_revenue"]
    ) * 100

    df["profitability_status"] = df["profit_margin"].apply(
        classify_profitability
    )
    return df


def classify_profitability(margin):
    if margin >= 30:
        return "High"

    if margin >= 20:
        return "Moderate"

    return "Low"
# print(f"Dataset: {df}")

# print("\nDataset Information:")
# df.info()

# print(f"\nStatical Summary: {df.describe()}")

# print(f"Column Names: {df.columns}")

# print(f"Number of Rows and Column: {df.shape}")

# Calculating profit for each shipment
# df["profit"] = df["selling_price"] - df["cost"]

# # Calculate profit margin
# df["profit_margin"] = (
#     df["profit"] / df["selling_price"]
# ) * 100

# # print("\nShipment Analysis")
# # print(df)

# # Calculating business KPIs
# total_revenue = df["selling_price"].sum()
# total_cost = df["cost"].sum()
# totla_profit = df["profit"].sum()
# overll_profit_margin = (
#     totla_profit / total_revenue
# ) * 100
# average_profit_margin = df["profit_margin"].mean()

# print("\nBusiness KPIs:")
# print(f"Total Revenue: ${total_revenue:,.2f}")
# print(f"Total Cost: ${total_cost:,.2f}")
# print(f"Total Profit: ${totla_profit:,.3f}")
# print(f"Average Profit Margin: {average_profit_margin:.2f}%")
# print(f"Overall Profit Margin: {overll_profit_margin:.2f}%")

# # Anlayze performance by country

# country_analysis = (
#     df.groupby("country").agg(
#         total_revenue=("selling_price", "sum"),
#         total_cost=("cost", "sum"),
#         total_profit=("profit", "sum"),
#         shipment_count=("shipment_id", "count")
#     )
#     .reset_index()
# )

# country_analysis["profit_margin"] = (
#     country_analysis["total_profit"]
#     / country_analysis["total_revenue"]
# ) * 100

# print("\nCountry Performance:")
# print(country_analysis)
