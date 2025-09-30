from fastapi import APIRouter, HTTPException, Path, Query, status
from bson import ObjectId

from database.database import exercise_collection, activity_collection
from schema.exercise_schemas import ExercisesSchema, ExercisesResponse
from helpers.exercise_helpers import exercise_helper

router = APIRouter()

#POST
@router.post("/", response_model=ExercisesResponse, status_code=status.HTTP_201_CREATED)
async def create_exercise(exercise: ExercisesSchema):
    result = await exercise_collection.insert_one(exercise.dict())
    saved = await exercise_collection.find_one({"_id": result.inserted_id})
    return await exercise_helper(saved)

#GET
@router.get("/", response_model=list[ExercisesResponse])
async def get_exercises():
    exercises = []
    async for ex in exercise_collection.find():
        exercises.append( await exercise_helper(ex))
    return exercises

#GET BY ID
@router.get("/{id}", response_model=ExercisesResponse)
async def get_exercise(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    ex = await exercise_collection.find_one({"_id": ObjectId(id)})
    if not ex:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")
    return await exercise_helper(ex)


#PUT
@router.put("/{id}", response_model=ExercisesResponse)
async def update_exercise(id: str, data: ExercisesSchema):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    update_result = await exercise_collection.update_one(
        {"_id": ObjectId(id)}, {"$set": data.dict()}
    )
    if update_result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado o sin cambios")
    updated = await exercise_collection.find_one({"_id": ObjectId(id)})
    return await exercise_helper(updated)

#DELETE
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exercise(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    result = await exercise_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")
    return
