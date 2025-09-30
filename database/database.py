from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv
load_dotenv()

import os

MONGO_URI = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(MONGO_URI, server_api=ServerApi('1'))

database = client.CreativeCraftDB  

activity_collection = database.get_collection("activities")
exercise_collection = database.get_collection("exercises")
image_data_collection = database.get_collection("image_data")

async def test_connection():
    try:
        await client.admin.command("ping")
        print(" Conexión exitosa a MongoDB Atlas")
    except Exception as e:
        print(" Error conectando a MongoDB:", e)
