PFLICHTFELDER = [ "bestellnummer", "kundenname", "artikelnummer", "menge"]


def pruefe_pflichtfelder(daten):
    for feld in PFLICHTFELDER:
        if daten[feld] is None:
            return feld + " fehlt"
    return None


if __name__ == "__main__":
    vollstaendig = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": 5}
    ohne_menge = {"bestellnummer": "B-2", "kundenname": "Kunde2", "artikelnummer": "S-456", "menge": None}

    print(pruefe_pflichtfelder(vollstaendig))
    print(pruefe_pflichtfelder(ohne_menge))