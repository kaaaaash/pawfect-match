from fastapi import APIRouter, HTTPException

from ..pets_store import get_all_pets, get_pet

router = APIRouter(prefix="/api", tags=["pets"])


@router.get("/pets")
def list_pets(city: str | None = None, species: str | None = None):
    pets = get_all_pets()
    if city:
        pets = [p for p in pets if p.get("city", "").lower() == city.lower()]
    if species:
        pets = [p for p in pets if p.get("species") == species]
    return {"pets": pets}


@router.get("/pets/{pet_id}")
def get_one(pet_id: str):
    pet = get_pet(pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return pet
