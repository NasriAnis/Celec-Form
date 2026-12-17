# CELEC — Registration Form

A minimal registration form. Participants fill in their info and it's saved to a local SQLite database.

- **Frontend:** plain HTML / CSS / JS
- **Backend:** FastAPI
- **Database:** SQLite (`data.db`, created automatically)

## Project layout

```
web_form/
├── main.py              # FastAPI app: serves the page + POST /api/participants
├── requirements.txt     # fastapi, uvicorn
├── data.db              # SQLite database (created on first run)
├── .venv/               # local virtual environment
├── icon/
│   └── celec_icon.jpeg  # logo
└── frontend/
    ├── index.html       # the form
    ├── style.css        # white + blue styling
    └── script.js        # sends the form to the backend
```

## Setup

Everything stays inside this folder (local venv, nothing installed system-wide).

```bash
cd web_form
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

```bash
.venv/bin/uvicorn main:app --reload
```

Open http://localhost:8000

To make it reachable from other devices on your network:

```bash
.venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
```

## Form fields

| Field | Required | Notes |
|---|---|---|
| Nom / Prénom | yes | |
| Discord username | yes | |
| Niveau | yes | Beginner, Intermediate, Expert, Supreme |
| Portfolio / GitHub | no | must be a URL |
| Domaines d'intérêt | yes (at least one) | Frontend, Backend, Cybersecurity, Mobile, AI / Data, DevOps, Embedded, UI/UX |

To change the domain list, edit the checkboxes in `frontend/index.html`.

## Viewing submissions

All entries are in the `participants` table of `data.db`:

```bash
.venv/bin/python -c "import sqlite3;[print(r) for r in sqlite3.connect('data.db').execute('select * from participants')]"
```

Or with the sqlite3 CLI:

```bash
sqlite3 data.db "select * from participants;"
```

Columns: `id, nom, prenom, discord, niveau, links, domains, created_at`. The `domains` column holds the chosen domains as one comma-separated string.
