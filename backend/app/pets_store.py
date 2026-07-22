"""Loads seed pets from data/pets.json.

Swap this for Firebase Firestore later without changing the routers:
just keep the same get_all_pets() / get_pet() signatures.
"""
import json
from pathlib import Path
from functools import lru_cache

_DATA = Path(__file__).parent / "data" / "pets.json"


@lru_cache(maxsize=1)
def get_all_pets() -> list:
    with open(_DATA, "r", encoding="utf-8") as f:
        return json.load(f)


def get_pet(pet_id: str) -> dict | None:
    return next((p for p in get_all_pets() if p["id"] == pet_id), None)
