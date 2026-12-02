from pruefung import pruefe_pflichtfelder


def test_alles_vollstaendig():
    daten = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": 5}
    assert pruefe_pflichtfelder(daten) is None                      


def test_menge_fehlt():
    daten = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": None} 
    assert pruefe_pflichtfelder(daten) == "menge fehlt"                     


def test_mehrere_felder_fehlen():
    daten = {"bestellnummer": None, "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": None}
    assert pruefe_pflichtfelder(daten) == "bestellnummer fehlt"                    


def test_adresse_ist_kein_pflichtfeld():
    daten = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": 5, "adresse": None}
    assert pruefe_pflichtfelder(daten) is None       

def test_menge_negativ():
    daten = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": -5}   
    assert pruefe_pflichtfelder(daten) == "menge ungültig"        

def test_menge_null():
    daten = {"bestellnummer": "B-1", "kundenname": "Kunde1", "artikelnummer": "S-123", "menge": 0}
    assert pruefe_pflichtfelder(daten) == "menge ungültig"                           