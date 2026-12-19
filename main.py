import os
import sqlite3
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE = Path(__file__).parent
DB = Path(os.getenv("DB_PATH", BASE / "data.db"))
DB.parent.mkdir(parents=True, exist_ok=True)

with sqlite3.connect(DB) as con:
    con.execute("""CREATE TABLE IF NOT EXISTS participants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        prenom TEXT NOT NULL,
        discord TEXT NOT NULL,
        niveau TEXT NOT NULL,
        links TEXT,
        domains TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""")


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
    with sqlite3.connect(DB) as con:
        con.execute(
            "INSERT INTO participants (nom, prenom, discord, niveau, links, domains) VALUES (?, ?, ?, ?, ?, ?)",
            (p.nom, p.prenom, p.discord, p.niveau, p.links, ", ".join(p.domains)),
        )
    return {"ok": True}

@app.get("/api/participants")
def get_participants():
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        rows = con.execute(
            "SELECT id, nom, prenom, discord, niveau, links, domains, created_at "
            "FROM participants ORDER BY id"
        ).fetchall()
    return [
        {
            **dict(row),
            "domains": row["domains"].split(", ") if row["domains"] else [],
        }
        for row in rows
    ]


@app.get("/")
def index():
    return FileResponse(BASE / "frontend" / "index.html")


app.mount("/icon", StaticFiles(directory=BASE / "icon"), name="icon")
app.mount("/static", StaticFiles(directory=BASE / "frontend"), name="static")
