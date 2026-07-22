# Pawfect Match 🐾

An AI-powered pet adoption companion that matches people to their ideal pet by
lifestyle — then supports them with chat, care guides, and more.

> Built for the Gen AI & Cloud Computing final project.
> Team: Aaroh + Sinchana + Marvel.

---

## Tech stack

| Layer      | Choice                                             |
|------------|----------------------------------------------------|
| Frontend   | React + Vite + Tailwind CSS                        |
| Backend    | Python FastAPI (secures the Gemini API key)        |
| LLM        | Google Gemini 2.0 Flash (free tier), streaming     |
| Data       | Seed `pets.json` now → Firebase Firestore later    |
| Container  | Docker (multi-stage)                               |
| Deploy     | AWS App Runner (public HTTPS)                       |

---

## Project structure

```
pawfect-match/
├─ backend/            FastAPI app
│  ├─ app/
│  │  ├─ main.py        app + routes + serves built frontend
│  │  ├─ gemini_client.py  Gemini wrapper (key stays server-side)
│  │  ├─ prompts.py     all system prompts (prompt-engineering log)
│  │  ├─ routers/       pets, match, chat, care, names
│  │  └─ data/pets.json seed pets (Sinchana: expand this)
│  └─ requirements.txt
├─ frontend/           React + Vite + Tailwind
│  └─ src/
│     ├─ App.jsx
│     ├─ api.js
│     └─ components/    Quiz, MatchResults, ReadinessMeter, MatchDashboard, Chat, PetCard
├─ Dockerfile
└─ README.md
```

---

## Local setup

### 1. Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then paste your free Gemini key into .env
uvicorn app.main:app --reload --port 8000
```
Backend runs at http://localhost:8000 (API docs at `/docs`).
Get a free Gemini key: https://aistudio.google.com/app/apikey

### 2. Frontend (separate terminal)
```bash
cd frontend
npm install
npm run dev
```
App runs at http://localhost:5173 (Vite proxies `/api` to the backend).

---

## API endpoints

| Method | Path              | Purpose                          |
|--------|-------------------|----------------------------------|
| GET    | `/api/pets`       | List pets (optional `city`,`species`) |
| GET    | `/api/pets/{id}`  | Single pet                       |
| POST   | `/api/match`      | Lifestyle answers → AI matches   |
| POST   | `/api/chat`       | Streaming chat assistant         |
| POST   | `/api/care-guide` | Streaming care guide             |
| POST   | `/api/name-ideas` | Name suggestions (JSON)          |
| GET    | `/healthz`        | Health check (for App Runner)    |

---

## Docker (single container)

```bash
docker build -t pawfect-match .
docker run -p 8000:8000 --env-file backend/.env pawfect-match
# open http://localhost:8000
```

---

## Deploy to AWS App Runner (high level)

1. Build & push the image to Amazon ECR.
2. Create an App Runner service from that image.
3. Set the `GEMINI_API_KEY` env var in the service config.
4. Health check path: `/healthz`.
5. Grab the public HTTPS URL → add it to the Concept Note + Report.

> ⚠️ Do the Docker + AWS steps early, not the night before.

---

## Team workflow

- **Aaroh** — app build (backend + frontend) + AWS deployment.
- **Sinchana** — `pets.json` dataset, UI/design polish, copy.
- **Marvel** — Concept Note, prompt-engineering log, QA + report.

Branch per feature, open PRs into `main`.
