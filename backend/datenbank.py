from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine


class Base(DeclarativeBase):
    pass


class Bestellung(Base):
    __tablename__ = "bestellungen"

    # automatisch
    id: Mapped[int] = mapped_column(primary_key=True)
    erstellt_am: Mapped[datetime] = mapped_column(default=datetime.now)

    # aus der KI-Extraktion (dürfen leer sein)
    bestellnummer: Mapped[str | None]
    kundenname: Mapped[str | None]
    artikelnummer: Mapped[str | None]
    menge: Mapped[int | None]
    datum: Mapped[str | None]
    adresse: Mapped[str | None]

    # vom System / ERP
    status: Mapped[str] = mapped_column(default="neu")
    fehlergrund: Mapped[str | None]
    auftragsnummer: Mapped[str | None]

# Verbindung zur Datenbank 
engine = create_engine("sqlite:///bestellungen.db")

# Tabelle anlegen, falls sie noch nicht existiert
Base.metadata.create_all(engine)

