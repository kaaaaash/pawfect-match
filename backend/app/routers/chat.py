from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from ..gemini_client import stream_text
from ..pets_store import get_pet
from ..prompts import CHAT_SYSTEM
from ..schemas import ChatRequest

router = APIRouter(prefix="/api", tags=["chat"])


def _build_prompt(req: ChatRequest) -> str:
    context = ""
    if req.pet_id:
        pet = get_pet(req.pet_id)
        if pet:
            context = f"The user is asking about this pet:\n{pet}\n\n"
    convo = "\n".join(f"{m.role}: {m.content}" for m in req.messages)
    return f"{context}Conversation so far:\n{convo}\n\nassistant:"


@router.post("/chat")
def chat(req: ChatRequest):
    prompt = _build_prompt(req)

    def token_stream():
        try:
            for chunk in stream_text(CHAT_SYSTEM, prompt):
                yield chunk
        except RuntimeError as e:
            yield f"[Setup needed] {e}"
        except Exception as e:
            yield f"[Error] {e}"

    return StreamingResponse(token_stream(), media_type="text/plain")
