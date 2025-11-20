from fastapi import APIRouter, Depends, HTTPException, status
from bson import ObjectId

from auth.internal_dep import get_internal_principal
from database.database import activity_collection, exercise_collection
from schema.activity_schemas import ActivitySchema, ActivityResponse
from helpers.activity_helpers import activity_helper

router = APIRouter()
from fastapi import Path, Body


#POST 
@router.post("/", response_model=ActivityResponse, status_code=status.HTTP_201_CREATED)
async def create_activity(activity: ActivitySchema, principal=Depends(get_internal_principal)):
    result = await activity_collection.insert_one(activity.dict())
    saved = await activity_collection.find_one({"_id": result.inserted_id})
    return await activity_helper(saved)

#GET
@router.get("/", response_model=list[ActivityResponse])
async def get_activities(principal=Depends(get_internal_principal)):
    activities = []
    async for activity in activity_collection.find():
        activities.append(await activity_helper(activity))
    return activities

#GET BY ID
@router.get("/{id}", response_model=ActivityResponse)
async def get_activity(id: str, principal=Depends(get_internal_principal)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    activity = await activity_collection.find_one({"_id": ObjectId(id)})
    if not activity:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return await activity_helper(activity)

#PUT
@router.put("/{id}", response_model=ActivityResponse)
async def update_activity(id: str, data: ActivitySchema, principal=Depends(get_internal_principal)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    update_result = await activity_collection.update_one(
        {"_id": ObjectId(id)}, {"$set": data.dict()}
    )
    if update_result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Actividad no encontrada o sin cambios")
    updated = await activity_collection.find_one({"_id": ObjectId(id)})
    return await activity_helper(updated)

#DELETE
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_activity(id: str, principal=Depends(get_internal_principal)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    result = await activity_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return
