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
├── Dockerfile           # container image
├── docker-compose.yml   # run with one command, DB kept in ./data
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

## Deploy with Docker

You need Docker with the Compose plugin installed on the server (`docker compose version` should work).

### First start

```bash
cd web_form
docker compose up -d --build
```

- `--build` builds the image from the `Dockerfile`
- `-d` runs it in the background

Open http://localhost:8000 (or `http://<server-ip>:8000` from another machine).

The database is stored in `./data/data.db` on the host, so it survives restarts and rebuilds. To keep entries from a local run, copy your `data.db` to `data/data.db` before the first start.

### Everyday commands

| What | Command |
|---|---|
| See if it's running | `docker compose ps` |
| Follow the logs | `docker compose logs -f` |
| Restart | `docker compose restart` |
| Stop | `docker compose down` |
| Start again (no changes) | `docker compose up -d` |
| Apply code changes | `docker compose up -d --build` |

### Change the port

Edit `docker-compose.yml` and change the left side of the port mapping, e.g. to serve on port 80:

```yaml
    ports:
      - "80:8000"
```

Then run `docker compose up -d`.

### View submissions

From the host:

```bash
sqlite3 data/data.db "select * from participants;"
```

Or from inside the container (no sqlite3 needed on the host):

```bash
docker compose exec web python -c "import sqlite3;[print(r) for r in sqlite3.connect('/app/data/data.db').execute('select * from participants')]"
```

### Back up the database

```bash
cp data/data.db data/backup-$(date +%F).db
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
