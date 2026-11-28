from fastapi import FastAPI
from extraktion_mock import extrahiere_bestellung
app = FastAPI()


@app.get("/")
def hallo():
    return {"nachricht": "Hallo, dies ist die Bestellungs-API!"}


@app.get("/test-bestellung")            
def test_bestellung():
    return extrahiere_bestellung()