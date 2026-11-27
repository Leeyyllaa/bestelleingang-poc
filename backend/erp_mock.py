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


def sende_mit_wiederholung(bestellung):
    for versuch in range(3):
        antwort = sende_an_erp(bestellung)
        if antwort["status"] != "technischer_fehler":
            return antwort
    return antwort

if __name__ == "__main__":
    test_bestellung = {"artikelnummer": "S-123"}
    print(sende_mit_wiederholung(test_bestellung))