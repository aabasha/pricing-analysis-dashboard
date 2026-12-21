from sqlalchemy import Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Country(Base):

    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    country_code: Mapped[str] = mapped_column(
        String(2),
        unique=True,
        nullable=False
    )

    country_name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )
    # retireve all shipments belong to a country
    shipments: Mapped[list["Shipment"]] = relationship(
        back_populates="country"
    )


class Shipment(Base):
    __tablename__ = "shipments"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    shipment_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
    )

    country_id: Mapped[float] = mapped_column(
        ForeignKey("countries.id"),
        nullable=False
    )

    country: Mapped["Country"] = relationship(
        back_populates="shipments"
    )

    weight: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    cost: Mapped[float] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    selling_price: Mapped[float] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
