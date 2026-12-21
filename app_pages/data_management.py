import streamlit as st
import pandas as pd

from services.data_validator import validate_shipments
from database.repository import (
    get_existing_shipment_ids,
    import_shipments
)

from services.resources import load_shipments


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

    try:
        uploaded_df = pd.read_csv(uploaded_file)

        st.subheader("Data Preview")

        st.dataframe(
            uploaded_df,
            width="stretch",
            hide_index=True
        )

        # Validate uploaded data
        errors = validate_shipments(uploaded_df)

        if errors:
            st.error("Data validation failed.")

            for error in errors:
                st.error(error)

        else:
            st.success("Data validation passed.")

            # Check database duplicates
            existing_ids = get_existing_shipment_ids()

            database_duplicates = uploaded_df[
                uploaded_df["shipment_id"].isin(existing_ids)
            ]["shipment_id"].unique()

            new_records = uploaded_df[
                ~uploaded_df["shipment_id"].isin(existing_ids)
            ]

            if len(database_duplicates) > 0:
                st.warning(
                    f"{len(database_duplicates)} shipment IDs "
                    f"already exist and will be skipped: "
                    f"{list(database_duplicates)}"
                )

            if new_records.empty:
                st.info(
                    "All uploaded shipments already exist. "
                    "Nothing to import."
                )

            else:
                st.info(
                    f"{len(new_records)} new shipments are ready to import."
                )

                if st.button("Import Shipments", type="primary"):

                    imported_count, skipped_count = import_shipments(
                        uploaded_df
                    )

                    load_shipments.clear()

                    st.success(
                        f"Import completed: {imported_count} records "
                        f"imported, {skipped_count} records skipped."
                    )

    except Exception as error:
        st.error(f"Unable to process the uploaded file: {error}")
