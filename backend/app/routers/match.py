import json

from fastapi import APIRouter, HTTPException

from ..gemini_client import generate_json
from ..pets_store import get_all_pets
from ..prompts import MATCHER_SYSTEM
from ..schemas import QuizAnswers

router = APIRouter(prefix="/api", tags=["match"])


@router.post("/match")
def match(answers: QuizAnswers):
    pets = get_all_pets()
    user_prompt = (
        "ADOPTABLE PETS (only recommend from this list):\n"
        + json.dumps(pets, ensure_ascii=False)
        + "\n\nUSER LIFESTYLE ANSWERS:\n"
        + json.dumps(answers.model_dump(), ensure_ascii=False)
    )
    try:
        return generate_json(MATCHER_SYSTEM, user_prompt)
    except RuntimeError as e:
        # No API key configured yet
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Match failed: {e}")
