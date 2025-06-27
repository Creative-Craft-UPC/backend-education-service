from fastapi import APIRouter, HTTPException, Path, Query, status
from bson import ObjectId

from database.database import exercice_collection, activity_collection
from schema.exercice_schemas import ExercicesSchema, ExercicesResponse
from helpers.exercice_helpers import exercice_helper

router = APIRouter()

#POST
@router.post("/", response_model=ExercicesResponse, status_code=status.HTTP_201_CREATED)
async def create_exercice(exercice: ExercicesSchema):
    result = await exercice_collection.insert_one(exercice.dict())
    saved = await exercice_collection.find_one({"_id": result.inserted_id})
    return await exercice_helper(saved)

#GET
@router.get("/", response_model=list[ExercicesResponse])
async def get_exercices():
    exercices = []
    async for ex in exercice_collection.find():
        exercices.append( await exercice_helper(ex))
    return exercices

#GET BY ID
@router.get("/{id}", response_model=ExercicesResponse)
async def get_exercice(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    ex = await exercice_collection.find_one({"_id": ObjectId(id)})
    if not ex:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")
    return await exercice_helper(ex)


#PUT
@router.put("/{id}", response_model=ExercicesResponse)
async def update_exercice(id: str, data: ExercicesSchema):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    update_result = await exercice_collection.update_one(
        {"_id": ObjectId(id)}, {"$set": data.dict()}
    )
    if update_result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado o sin cambios")
    updated = await exercice_collection.find_one({"_id": ObjectId(id)})
    return await exercice_helper(updated)

#DELETE
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exercice(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    result = await exercice_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")
    return
