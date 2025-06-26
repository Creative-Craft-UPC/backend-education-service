
from typing_extensions import Annotated
from pydantic import BaseModel, Field, StringConstraints


class ImageDataSchema(BaseModel):
    image_url: str = Field(..., example="https://gcp.com/images/alegria.png")
    description: str = Field(..., example="En la imagen se ve a un niño saludando.")
    type: Annotated[str, StringConstraints(pattern="^(real|animada|pictograma)")] = Field(..., example="animada")
    concept: Annotated[str, StringConstraints(pattern="^(alegria|tristeza|asco|miedo|enojo|sorpresa|decir_hola|decir_adios|decir_gracias|decir_muy_bien|pedir_permiso|pedir_ayuda)"
                                              )] = Field(..., example="alegria")

class ImageDataResponse(ImageDataSchema):
    id: str = Field(..., example="665f1b0c543ed91f9a1d0ef9")