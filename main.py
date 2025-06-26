from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn
from routes import activity_routes, exercice_routes, image_data_routes
from database.database import test_connection


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Evento de inicio (startup)
    await test_connection()
    yield
    # Evento de cierre (shutdown)
    print("Cerrando la aplicación...")

app = FastAPI(lifespan=lifespan)

app.include_router(activity_routes.router, prefix="/activities", tags=["activities"])
app.include_router(exercice_routes.router, prefix="/exercices", tags=["exercices"])
app.include_router(image_data_routes.router, prefix="/image-data", tags=["image-data"])
