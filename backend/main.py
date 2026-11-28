from fastapi import FastAPI
from extraktion_mock import extrahiere_bestellung
from datenbank import engine, Bestellung 
from sqlalchemy.orm import Session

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
        return {"id": bestellung.id, "status": bestellung.status}