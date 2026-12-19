# CELEC — Registration Form

A minimal registration form. Participants fill in their info and it's saved to a MongoDB database (MongoDB Atlas).

- **Frontend:** plain HTML / CSS / JS
- **Backend:** FastAPI
- **Database:** MongoDB Atlas (database `celec`, collection `participants`)

## Project layout

```
web_form/
├── main.py              # FastAPI app: serves the page + the API
├── requirements.txt     # fastapi, uvicorn, pymongo
├── Dockerfile           # container image
├── docker-compose.yml   # run with Docker in one command
├── .venv/               # local virtual environment (not committed)
├── icon/
│   └── image.png        # logo
└── frontend/
    ├── index.html       # the form
    ├── style.css        # white + blue styling
    └── script.js        # sends the form to the backend
```

## API

| Method | Path | What it does |
|---|---|---|
| `GET` | `/` | The form page |
| `POST` | `/api/participants` | Saves a participant, replies `{"ok": true}` |
| `GET` | `/api/participants` | Returns all participants as JSON, oldest first |

The form shows "Merci ! Ton inscription a été enregistrée." only when the server confirms the entry was saved; otherwise it shows an error.

> ⚠️ `GET /api/participants` has no password: anyone who knows the URL can read all submissions. Protect or remove it before sharing the site publicly.

## Database setup (MongoDB Atlas)

1. Create a free cluster on [MongoDB Atlas](https://www.mongodb.com/atlas).
2. **Database & Network Access → Database Users:** create a user with read/write access. Use a password with letters and numbers only (special characters like `@ : / ? #` break the connection string).
3. **Database & Network Access → IP Access List:** add `0.0.0.0/0` (needed for Vercel, which has no fixed IP).
4. **Connect → Drivers → Python:** copy the connection string and replace `<db_password>` with the real password:
   ```
   mongodb+srv://USER:PASSWORD@cluster0.xxxxx.mongodb.net/
   ```

The app reads this string from the `MONGODB_URI` environment variable. **Never put it in the code or commit it** — `.env` files are git-ignored for this reason.

The database and collection are created automatically on the first submission.

## Run locally

Everything stays inside this folder (local venv, nothing installed system-wide).

```bash
cd web_form
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

export MONGODB_URI='mongodb+srv://USER:PASSWORD@cluster0.xxxxx.mongodb.net/'
.venv/bin/uvicorn main:app --reload
```

Open http://localhost:8000

## Deploy on Vercel

1. Import the GitHub repo in Vercel. Leave **Build Command**, **Output Directory** and **Install Command** empty — Vercel detects FastAPI from `requirements.txt` and `main.py`.
2. **Settings → Environment Variables:** add `MONGODB_URI` with your connection string.
3. Redeploy (environment variables only apply to new deployments).

Vercel doesn't use the `Dockerfile`; it runs `main.py` directly.

## Deploy with Docker (any server)

Needs Docker with the Compose plugin.

```bash
export MONGODB_URI='mongodb+srv://USER:PASSWORD@cluster0.xxxxx.mongodb.net/'
docker compose up -d --build
```

Open http://localhost:8000 (or `http://<server-ip>:8000`).

| What | Command |
|---|---|
| See if it's running | `docker compose ps` |
| Follow the logs | `docker compose logs -f` |
| Restart | `docker compose restart` |
| Stop | `docker compose down` |
| Apply code changes | `docker compose up -d --build` |

To serve on another port, change the left side of `"8000:8000"` in `docker-compose.yml` (e.g. `"80:8000"`).

## Viewing submissions

- **Browser:** open `/api/participants` on your site, e.g. http://localhost:8000/api/participants
- **Atlas:** Data Explorer → `celec` → `participants`

Each entry looks like:

```json
{
  "_id": "6763f1...",
  "nom": "Ali",
  "prenom": "B",
  "discord": "ali#2",
  "niveau": "Beginner",
  "links": "https://github.com/ali",
  "domains": ["Frontend", "Backend"],
  "created_at": "2026-12-19T21:10:00"
}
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
