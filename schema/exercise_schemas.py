
from typing import Annotated, List, Optional
from pydantic import BaseModel, Field, StringConstraints

from schema.activity_base_schema import ActivityBase

class ExercisesSchema(ActivityBase):
    audio: Optional[str] = Field(..., example="audio_exercise_3781j3i190djd38.mp3")
    question: Optional[str] = Field(None, example="¿Cómo se siente el niño?")
    answer: str = Field(..., example="alegria")
    options: List[str] = Field(default_factory=list, example=["alegría", "tristeza", "temor"])
    image_options: List[str] = Field(default_factory=list, example=["alegría.png", "tristeza.png", "temor.png"])
    principal_image: Optional[str] = Field(None, example="main_image.png")


class ExercisesResponse(ExercisesSchema):
    id: str = Field(..., example="665f1b0c543ed91f9a1d0ef9")
