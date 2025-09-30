from typing import Annotated, List, Optional
from pydantic import BaseModel, Field, StringConstraints

from schema.activity_base_schema import ActivityBase
from schema.exercise_schemas import ExercisesResponse 

class ActivitySchema(ActivityBase):
    instructions: Annotated[str, StringConstraints(min_length=1)] = Field(..., example="Escucha atentamente el audio, espera a que termine y selecciona la emoción que expresa.")
    statement: Annotated[str, StringConstraints(min_length=1)] = Field(None, example="Arma el rompecabezas")
    audio: Optional[str] = Field(..., example="audio_exercise_3781j3i190djd38.mp3")


class ActivityResponse(ActivitySchema):
    id: str = Field(..., example="665f1b0c543ed91f9a1d0ef9")
