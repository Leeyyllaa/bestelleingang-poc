from fastapi import FastAPI
from extraktion_mock import extrahiere_bestellung
from datenbank import engine, Bestellung 
from sqlalchemy.orm import Session
from pruefung import pruefe_pflichtfelder, ist_duplikat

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

        # 🔍 Prüfung
        fehler = pruefe_pflichtfelder(daten)         

        if ist_duplikat(session, bestellung):                 
            bestellung.status = "duplikat"               
        elif fehler is not None:
            bestellung.status = "fehlerhaft"              
            bestellung.fehlergrund = fehler          

        session.commit()                           

        return {"id": bestellung.id, "status": bestellung.status, "fehlergrund": bestellung.fehlergrund}