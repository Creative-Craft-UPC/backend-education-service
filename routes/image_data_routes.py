from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, status
from auth.internal_dep import get_internal_principal
from database.database import image_data_collection
from helpers.image_data_helper import image_data_helper
from schema.image_data_schema import ImageDataResponse, ImageDataSchema


router = APIRouter()

@router.post("/", response_model=list[ImageDataResponse],status_code=status.HTTP_201_CREATED)
async def create_images_data(images_data_list: list[ImageDataSchema]):
    documents = [data.model_dump() for data in images_data_list]
    response = await image_data_collection.insert_many(documents)
    inserted_docs = []
    for _id, doc in zip(response.inserted_ids, documents):
        doc["_id"] = _id  # importante para que el helper pueda funcionar
        inserted_docs.append(image_data_helper(doc))

    return inserted_docs


@router.get("/{type}/concept/{concept}", response_model=ImageDataResponse)
async def get_image_data_by_type_and_concept(
    type: Literal["real", "animada", "pictograma"], 
    concept: Literal[
        "alegria", "tristeza", "asco", "miedo", "enojo", "sorpresa",
        "decir_hola", "decir_adios", "decir_gracias", "decir_muy_bien",
        "pedir_permiso", "pedir_ayuda"], principal=Depends(get_internal_principal)
                                             ):
    pipeline = [
        {"$match": {"type": type, "concept": concept}},
        {"$sample": {"size": 1}}  # Devuelve 1 documento aleatorio
    ]

    cursor = image_data_collection.aggregate(pipeline)
    image_data = await cursor.to_list(length=1)

    if not image_data:
        raise HTTPException(status_code=404, detail="No se encontró ninguna imagen con ese tipo y concepto.")

    return ImageDataResponse(**image_data_helper(image_data[0]))