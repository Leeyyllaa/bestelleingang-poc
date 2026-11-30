from sqlalchemy import select
from datenbank import Bestellung

PFLICHTFELDER = [ "bestellnummer", "kundenname", "artikelnummer", "menge"]


def pruefe_pflichtfelder(daten):
    for feld in PFLICHTFELDER:
        if daten[feld] is None:
            return feld + " fehlt"

    if daten["menge"] <= 0:                   
        return "menge ungültig" 
    return None



def ist_duplikat(session, bestellung):
    if bestellung.bestellnummer is None:
        return False                                  

    frueher = session.scalar(
        select( Bestellung).where(                         
            Bestellung.bestellnummer == bestellung.bestellnummer,      
            Bestellung.id < bestellung.id,       
        )
    )
    return frueher is not None

if __name__ == "__main__":
    vollstaendig = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": 5}
    ohne_menge = {"bestellnummer": "B-2", "kundenname": "Kunde2", "artikelnummer": "S-456", "menge": None}

    print(pruefe_pflichtfelder(vollstaendig))
    print(pruefe_pflichtfelder(ohne_menge))