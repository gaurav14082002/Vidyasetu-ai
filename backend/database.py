import os
from pathlib import Path
from dotenv import load_dotenv
from beanie import init_beanie
from pymongo import AsyncMongoClient

from models import Student

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "vidyasetu_ai")


async def connect_to_mongo() -> AsyncMongoClient:
    try:
        client = AsyncMongoClient(MONGODB_URL)
        await client.admin.command("ping")
        await init_beanie(
            database=client[MONGODB_DB_NAME],
            document_models=[Student],
        )
        print(f"DB connected successfully (database: {MONGODB_DB_NAME})")
        return client
    except Exception as err:
        print(f"DB connection failed: {err}")
        raise
