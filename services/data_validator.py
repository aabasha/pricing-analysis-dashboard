import pandas as pd


REQUIRED_COLUMNS = [
    "shipment_id",
    "country",
    "weight",
    "cost",
    "selling_price",
    "quantity"
]

NUMERIC_COLUMNS = [
    "weight",
    "cost",
    "selling_price",
    "quantity"
]


def validate_shipments(df: pd.DataFrame) -> list[str]:
    """
    Validate shipment data structure, data types,
    completeness, business rules, and duplicate IDs.

    Returns a list of validation errors.
    """

    errors = []

    # 1. Validate required columns
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )
        return errors

    # 2. Check missing values
    if df[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("The CSV contains missing values.")

    # 3. Validate numeric data types
    for column in NUMERIC_COLUMNS:
        if not pd.api.types.is_numeric_dtype(df[column]):
            errors.append(
                f"Column '{column}' must contain numeric values."
            )

    # Stop numeric business-rule checks if data types are invalid
    if any(
        not pd.api.types.is_numeric_dtype(df[column])
        for column in NUMERIC_COLUMNS
    ):
        return errors

    # 4. Validate business rules
    if (df["weight"] <= 0).any():
        errors.append("Weight must be greater than zero.")

    if (df["cost"] < 0).any():
        errors.append("Cost cannot be negative.")

    if (df["selling_price"] <= 0).any():
        errors.append("Selling price must be greater than zero.")

    if (df["quantity"] <= 0).any():
        errors.append("Quantity must be greater than zero.")

    if (df["quantity"] % 1 != 0).any():
        errors.append("Quantity must contain whole numbers.")

    # 5. Validate shipment IDs
    if df["shipment_id"].astype(str).str.strip().eq("").any():
        errors.append("Shipment IDs cannot be empty.")

    # 6. Validate country values
    if df["country"].astype(str).str.strip().eq("").any():
        errors.append("Country values cannot be empty.")

    # 7. Check duplicate IDs within uploaded file
    duplicate_ids = df[
        df["shipment_id"].duplicated(keep=False)
    ]["shipment_id"].unique()

    if len(duplicate_ids) > 0:
        errors.append(
            f"Duplicate shipment IDs found: {list(duplicate_ids)}"
        )

    return errors
