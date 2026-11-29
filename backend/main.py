from fastapi import FastAPI
from extraktion_mock import extrahiere_bestellung
from datenbank import engine, Bestellung 
from sqlalchemy.orm import Session
from pruefung import pruefe_pflichtfelder, ist_duplikat
from erp_mock import sende_mit_wiederholung
from sqlalchemy import select 

app = FastAPI()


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