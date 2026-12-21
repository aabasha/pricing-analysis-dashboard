import pandas as pd

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from database.models import Shipment, Country
from database.connection import create_database_engine


def get_existing_shipment_ids():

    engine = create_database_engine()

    try:
        with Session(engine) as session:
            existing_ids = set(
                session.scalars(
                    select(Shipment.shipment_id)
                ).all()
            )

        return existing_ids

    finally:
        engine.dispose()


def get_all_shipments(engine):

    with engine.connect() as connection:
        query = """
                SELECT
                    s.shipment_id,
                    c.country_name AS country,
                    c.country_code,
                    s.weight,
                    s.cost,
                    s.selling_price,
                    s.quantity
                FROM shipments s
                JOIN countries c
                    ON s.country_id = c.id
                ORDER BY s.shipment_id                    
            """
        df = pd.read_sql(
            query,
            connection
        )

    return df


COUNTRY_MAPPING = {
    "UK": ("GB", "United Kingdom"),
    "Germany": ("DE", "Germany"),
    "KSA": ("SA", "Saudi Arabia"),
    "France": ("FR", "France"),
}


def import_shipments(df: pd.DataFrame):

    engine = create_database_engine()

    imported_count = 0
    skipped_count = 0

    try:
        with Session(engine) as session:

            with session.begin():

                countries = {}

                for csv_country in df["country"].unique():

                    if csv_country not in COUNTRY_MAPPING:
                        raise ValueError(
                            f"Unknown country: {csv_country}"
                        )

                    country_code, country_name = COUNTRY_MAPPING[csv_country]

                    country = session.scalar(
                        select(Country).where(
                            Country.country_code == country_code
                        )
                    )

                    if country is None:
                        country = Country(
                            country_code=country_code,
                            country_name=country_name
                        )

                        session.add(country)
                        session.flush()

                    countries[csv_country] = country

                existing_ids = set(
                    session.scalars(
                        select(Shipment.shipment_id)
                    ).all()
                )

                for _, row in df.iterrows():

                    if row["shipment_id"] in existing_ids:
                        skipped_count += 1
                        continue

                    shipment = Shipment(
                        shipment_id=row["shipment_id"],
                        country_id=countries[row["country"]].id,
                        weight=row["weight"],
                        cost=row["cost"],
                        selling_price=row["selling_price"],
                        quantity=row["quantity"]
                    )

                    session.add(shipment)
                    imported_count += 1

    finally:
        engine.dispose()

    return imported_count, skipped_count
