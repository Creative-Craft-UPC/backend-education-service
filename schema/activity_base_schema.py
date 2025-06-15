# schema/activity_base.py
from typing import Optional
from pydantic import BaseModel, Field, StringConstraints
from typing_extensions import Annotated

class ActivityBase(BaseModel):
    type: Annotated[str, StringConstraints(
        pattern="^(Escucha emoción|Historias|Resuelve problema)"
    )] = Field(..., example="Resuelve problema")
    subtype: Optional[Annotated[str, StringConstraints(
        pattern="^(emocional|social)"
    )]] = Field(None, example="emocional")

