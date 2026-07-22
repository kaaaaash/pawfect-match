from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from ..gemini_client import stream_text
from ..pets_store import get_pet
from ..prompts import CARE_SYSTEM
from ..schemas import CareRequest

router = APIRouter(prefix="/api", tags=["care"])


@router.post("/care-guide")
def care_guide(req: CareRequest):
    pet = get_pet(req.pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    prompt = f"Write a care guide for this pet:\n{pet}"

    def stream():
        try:
            for chunk in stream_text(CARE_SYSTEM, prompt):
                yield chunk
        except RuntimeError as e:
            yield f"[Setup needed] {e}"
        except Exception as e:
            yield f"[Error] {e}"

    return StreamingResponse(stream(), media_type="text/plain")
