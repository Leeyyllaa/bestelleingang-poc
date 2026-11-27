import random


def sende_an_erp(bestellung):
    wurf = random.randint(1, 10)

    if wurf == 1:
        return {
            "status": "technischer_fehler",
            "fehlergrund": "ERP nicht erreichbar",
        }
    elif wurf == 2:
        return {
            "status": "fachlicher_fehler",
            "fehlergrund": "Artikelnummer " + bestellung["artikelnummer"] + " im ERP unbekannt",
        }
    else:
        return {
            "status": "angenommen",
            "auftragsnummer": "A-" + str(random.randint(1000, 9999)),
        }