from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

signalements = []

class Signalement(BaseModel):
    id: int
    titre: str
    description: str
    latitude: float
    longitude: float
    statut: str

@app.post("/signalements/")
def create_signalement(signalement: Signalement):
    signalements.append(signalement)
    return signalement

@app.get("/signalements/", response_model=List[Signalement])
def get_signalements():
    return signalements