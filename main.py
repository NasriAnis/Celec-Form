import os
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pymongo import MongoClient

BASE = Path(__file__).parent

client = MongoClient(os.environ["MONGODB_URI"])
participants = client["celec"]["participants"]


class Participant(BaseModel):
    nom: str
    prenom: str
    discord: str
    niveau: str
    links: str = ""
    domains: list[str]


app = FastAPI()


@app.post("/api/participants")
def create(p: Participant):
    doc = p.model_dump()
    doc["created_at"] = datetime.now(timezone.utc)
    participants.insert_one(doc)
    return {"ok": True}


# @app.get("/api/participants")
# def get_participants():
#     return [{**d, "_id": str(d["_id"])} for d in participants.find().sort("created_at", 1)]


@app.get("/")
def index():
    return FileResponse(BASE / "frontend" / "index.html")


app.mount("/icon", StaticFiles(directory=BASE / "icon"), name="icon")
app.mount("/static", StaticFiles(directory=BASE / "frontend"), name="static")
