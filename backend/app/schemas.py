from typing import List, Optional

from pydantic import BaseModel


class QuizAnswers(BaseModel):
    home_type: Optional[str] = None       # apartment | house | farm
    occupation: Optional[str] = None      # wfh | office | student
    daily_time: Optional[str] = None      # <1h | 1-3h | 3h+
    experience: Optional[str] = None      # first-time | some | expert
    budget: Optional[str] = None          # low | medium | high
    pet_preference: Optional[str] = None  # dog | cat | either
    activity_level: Optional[str] = None  # low | medium | high
    kids_at_home: Optional[bool] = None
    city: Optional[str] = None


class ChatMessage(BaseModel):
    role: str   # "user" | "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    pet_id: Optional[str] = None


class CareRequest(BaseModel):
    pet_id: str


class NameRequest(BaseModel):
    pet_id: Optional[str] = None
    species: Optional[str] = None
    theme: Optional[str] = None
