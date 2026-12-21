import streamlit as st
import pandas as pd

from database.repository import get_existing_shipment_ids
from database.repository import import_shipments


st.title("Data Management")
st.write("Import, validate, and manage shipment data.")

st.divider()

st.subheader("Upload Shipment Data")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Upload a CSV file containing shipment records."
)

if uploaded_file is not None:

    uploaded_df = pd.read_csv(uploaded_file)

    required_columns = [
        "shipment_id",
        "country",
        "weight",
        "cost",
        "selling_price",
        "quantity"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in uploaded_df.columns
    ]

    if missing_columns:
        st.error(f"Missing required columns: {missing_columns}")

    else:
        st.success("CSV structure validation passed.")

        numeric_columns = [
            "weight",
            "cost",
            "selling_price",
            "quantity"
        ]

        errors = []

        # Check for missing values
        if uploaded_df[required_columns].isnull().any().any():
            errors.append("The CSV contains missing values.")

        # Check business rules
        if (uploaded_df["weight"] <= 0).any():
            errors.append("Weight must be greater than zero.")

        if (uploaded_df["cost"] < 0).any():
            errors.append("Cost cannot be negative.")

        if (uploaded_df["selling_price"] <= 0).any():
            errors.append("Selling price must be greater than zero.")

        if (uploaded_df["quantity"] <= 0).any():
            errors.append("Quantity must be greater than zero.")

        if (uploaded_df["quantity"] % 1 != 0).any():
            errors.append("Quantity must contain whole numbers.")

        # Check duplicate shipment IDs within the uploaded file
        duplicate_ids = uploaded_df[
            uploaded_df["shipment_id"].duplicated(keep=False)
        ]["shipment_id"].unique()

        if len(duplicate_ids) > 0:
            errors.append(
                f"Duplicate shipment IDs found: {list(duplicate_ids)}"
            )

        # Get existing shipment IDs from PostgreSQL
        existing_ids = get_existing_shipment_ids()
        new_records = uploaded_df[
            uploaded_df["shipment_id"].isin(existing_ids)
        ]
        # Check duplicate shipment IDs in the database
        database_duplicates = uploaded_df[
            uploaded_df["shipment_id"].isin(existing_ids)
        ]["shipment_id"].unique()

        if len(database_duplicates) > 0:
            st.warning(
                f"These shipment IDs already exist and will be skipped: "
                f"{list(database_duplicates)}"
            )

        # Check numeric columns
        for column in numeric_columns:
            if not pd.api.types.is_numeric_dtype(uploaded_df[column]):
                errors.append(
                    f"Column '{column}' must contain numeric values."
                )

        if errors:
            for error in errors:
                st.error(error)
        else:
            st.success("Data validation passed.")

        if not errors and not new_records.empty:

            st.divider()

            if st.button("Import Shipments", type="primary"):

                imported_count, skipped_count = import_shipments(uploaded_df)

                st.success(
                    f"Import completed: {imported_count} records imported, "
                    f"{skipped_count} records skipped."
                )
        elif not errors and new_records.empty:
            st.info(
                "All uploaded shipments already exist in the database. Nothing to import.")
        st.subheader("Data Preview")

        st.dataframe(
            uploaded_df,
            use_container_width=True,
            hide_index=True
        )
