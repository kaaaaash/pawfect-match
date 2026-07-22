"""Pawfect Match API entrypoint.

Run locally:  uvicorn app.main:app --reload --port 8000
Docs:         http://localhost:8000/docs
"""
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .config import CORS_ORIGINS
from .routers import care, chat, match, names, pets

app = FastAPI(title="Pawfect Match API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pets.router)
app.include_router(match.router)
app.include_router(chat.router)
app.include_router(care.router)
app.include_router(names.router)


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


# --- Serve the built frontend in production (single container) ---
# In dev you run Vite separately; in the Docker image the React build is copied
# to ./static and served here.
_STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.isdir(_STATIC_DIR):
    app.mount(
        "/assets",
        StaticFiles(directory=os.path.join(_STATIC_DIR, "assets")),
        name="assets",
    )

    @app.get("/{full_path:path}")
    def spa(full_path: str):
        index = os.path.join(_STATIC_DIR, "index.html")
        return FileResponse(index)
