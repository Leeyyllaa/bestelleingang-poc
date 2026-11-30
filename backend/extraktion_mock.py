import random


def extrahiere_bestellung():
    bestellung = {
        "bestellnummer": "B-2026-" + str(random.randint(1, 50)),
        "kundenname": random.choice(["Kunden1", "Kunden2", "Kunden3", "Kunden4", "Kunden5"]),
        "menge": random.randint(1, 50),
        "artikelnummer": random.choice(["S-123", "S-456", "S-789", "S-147", "S-258", "S-369"]),
        "datum": "2026-11-26",
        "adresse": random.choice(["Straße 1, Stadt 1, Land1", "Straße 2, Stadt 2, Land2", "Straße 3, Stadt 3, Land3"]),
    }

    if random.randint(1, 5) == 1:
        feld = random.choice(["bestellnummer", "kundenname", "artikelnummer", "menge"])
        bestellung[feld] = None

    return bestellung


if __name__ == "__main__":
    print(extrahiere_bestellung())