import pandas as pd

from database.repository import import_shipments


def main():
    df = pd.read_csv("data/shipments_01.csv")

    imported, skipped = import_shipments(df)

    print(f"Imported shipments: {imported}")
    print(f"Skipped shipments: {skipped}")


if __name__ == "__main__":
    main()
