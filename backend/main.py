from fastapi import FastAPI
from extraktion_mock import extrahiere_bestellung
from datenbank import engine, Bestellung 
from sqlalchemy.orm import Session
from pruefung import pruefe_pflichtfelder, ist_duplikat
from erp_mock import sende_mit_wiederholung
from sqlalchemy import select 
from datetime import date
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],     
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def hallo():
    return {"nachricht": "Hallo, dies ist die Bestellungs-API!"}


@app.get("/test-bestellung")            
def test_bestellung():
    return extrahiere_bestellung()

@app.post("/bestellungen")
def neue_bestellung():
    daten = extrahiere_bestellung()                                    
    with Session(engine) as session:
        bestellung = Bestellung(**daten)
        session.add(bestellung)
        session.commit()

        #Prüfung
        fehler = pruefe_pflichtfelder(daten)         

        if ist_duplikat(session, bestellung):
            bestellung.status = "duplikat"
        elif fehler is not None:
            bestellung.status = "fehlerhaft"
            bestellung.fehlergrund = fehler
        else:
            #ERP
            antwort = sende_mit_wiederholung(daten)             

            if antwort["status"] == "angenommen":                     
                bestellung.status = "uebermittelt"                      
                bestellung.auftragsnummer = antwort["auftragsnummer"]    
            elif antwort["status"] == "fachlicher_fehler":
                bestellung.status = "fehlerhaft"                      
                bestellung.fehlergrund = antwort["fehlergrund"]        
            else:
                bestellung.status = "technischer_fehler"                      
                bestellung.fehlergrund = antwort["fehlergrund"]          

        session.commit()                           

        return {"id": bestellung.id, "status": bestellung.status, "fehlergrund": bestellung.fehlergrund, "auftragsnummer": bestellung.auftragsnummer}

@app.get("/bestellungen") 
def alle_bestellungen():
    with Session(engine) as session:
        bestellungen = session.scalars(
            select(Bestellung).order_by(Bestellung.id.desc())
        ).all()
        return bestellungen

@app.get("/kpis")
def kpis():
    with Session(engine) as session:
        bestellungen = session.scalars(select(Bestellung)).all()
        gesamt = len(bestellungen)
        heute = 0
        fehler = 0

        for b in bestellungen:
            if b.erstellt_am.date() == date.today():
                heute = heute + 1
            if b.status in ["fehlerhaft", "technischer_fehler"]:
                fehler = fehler + 1    
        if gesamt == 0:
            fehlerquote = 0
        else:
            fehlerquote = round(fehler / gesamt * 100, 1)

        return {"bestellungen_heute": heute, "gesamt": gesamt, "fehlerquote": fehlerquote}