from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn
from routes import activity_routes, exercise_routes, image_data_routes
from database.database import test_connection
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Evento de inicio (startup)
    await test_connection()
    yield
    # Evento de cierre (shutdown)
    print("Cerrando la aplicación...")

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # O usa el dominio de tu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(activity_routes.router, prefix="/activities", tags=["activities"])
app.include_router(exercise_routes.router, prefix="/exercises", tags=["exercises"])
app.include_router(image_data_routes.router, prefix="/image-data", tags=["image-data"])
