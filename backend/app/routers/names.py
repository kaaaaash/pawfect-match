from fastapi import APIRouter, HTTPException

from ..gemini_client import generate_json
from ..pets_store import get_pet
from ..prompts import NAMES_SYSTEM
from ..schemas import NameRequest

router = APIRouter(prefix="/api", tags=["names"])


@router.post("/name-ideas")
def name_ideas(req: NameRequest):
    species = req.species or "pet"
    theme = req.theme
    if req.pet_id:
        pet = get_pet(req.pet_id)
        if pet:
            species = pet.get("species", species)
    prompt = f"Species: {species}. Theme: {theme or 'any'}. Suggest names."
    try:
        return generate_json(NAMES_SYSTEM, prompt)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Name generation failed: {e}")
