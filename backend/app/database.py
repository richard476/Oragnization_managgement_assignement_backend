# app/utils/database.py

from motor.motor_asyncio import AsyncIOMotorClient
from app.utils.config import settings 

client = AsyncIOMotorClient(settings.MONGO_URI)

# master DB stores organization metadata + admin credentials
master_db = client["master_database"]

# dynamic org collections will be accessed through:
# client["main_database"][<collection_name>]
main_db = client["main_database"]
