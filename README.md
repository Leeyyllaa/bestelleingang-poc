# Bestelleingang – Proof of Concept

Bestellungen kommen per E-Mail, werden automatisch ausgelesen, geprüft und an das ERP übergeben. Ein Dashboard zeigt den Status jeder Bestellung und Kennzahlen.

KI-Extraktion und ERP sind im PoC simuliert (Mocks).

## Prozess

![Prozessdiagramm](docs/prozessdiagramm.png)

Offene Fragen an den Kunden: [Fragenkatalog](docs/fragenkatalog.md)

## Architektur

| Teil | Technik |
| --- | --- |
| Dashboard mit Login | SvelteKit |
| API und Prozesslogik | Python, FastAPI |
| Datenbank | SQLite mit SQLAlchemy |
| KI und ERP | Mocks in Python |
| Tests | pytest |

Statuswerte: `neu`, `duplikat`, `fehlerhaft`, `technischer_fehler`, `uebermittelt`

## Starten

**Backend**

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

API-Dokumentation: http://127.0.0.1:8000/docs

**Frontend**

Datei `frontend/.env` anlegen mit einem Passwort:

```
LOGIN_PASSWORT=deinPasswort
```

```bash
cd frontend
npm install
npm run dev
```

Dashboard: http://localhost:5173

**Tests**

```bash
cd backend
pytest -v
```

## Annahmen

- Eine E-Mail = eine Bestellung mit einem Artikel.
- Pflichtfelder: Bestellnummer, Kundenname, Artikelnummer, Menge (größer als 0).
- Die Adresse ist kein Pflichtfeld, weil alle Kunden mit Adresse im ERP angelegt sind.
- Gleiche Bestellnummer = Duplikat. Zuerst wird auf Duplikat geprüft, dann auf Pflichtfelder.
- Bei technischem ERP-Fehler: bis zu 3 Versuche.
- Fehlerquote = (fehlerhaft + technischer_fehler) / alle Bestellungen. Duplikate zählen nicht als Fehler.
- Login im PoC: einfaches Passwort und Cookie.

## Ausblick

- **Azure:** E-Mail-Eingang mit Logic Apps, Prozesslogik in Azure Functions, Datenbank in Azure PostgreSQL, Login mit Microsoft Entra ID.
- **CI/CD:** GitHub Actions führt bei jedem Push die Tests aus und deployt nach Azure.
- **Microsoft Foundry:** erkennt, ob eine E-Mail eine Bestellung ist, und liest die Daten aus. Bei unsicherem Ergebnis prüft ein Mitarbeiter.

## Reflexion

- **Was lief gut?**
Ich habe Erfahrung mit Backend. Deshalb waren das Prozessdiagramm und das Backend für mich leichter.

- **Was war schwierig?**
SvelteKit habe ich zum ersten Mal benutzt. Dafür brauche ich noch mehr Zeit, um es besser zu verstehen.
