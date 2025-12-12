from motor.motor_asyncio import AsyncIOMotorClient
from app.utils.config import settings

client = AsyncIOMotorClient(settings.MONGO_URI)
master_db = client["master_database"]
main_db = client["main_database"]
