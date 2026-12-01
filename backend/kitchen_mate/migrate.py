"""Apply Kitchen Mate indexes and catalogue to the selected MongoDB environment.

Run once per environment after reviewing MONGODB_URL. Never runs at API startup.
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from .api import ensure_indexes_and_catalogue

async def main():
    url = os.environ.get('MONGODB_URL') or os.environ.get('MONGO_URL')
    if not url:
        raise RuntimeError('MONGODB_URL or MONGO_URL is required')
    client = AsyncIOMotorClient(url, serverSelectionTimeoutMS=10000)
    try:
        await client.admin.command('ping')
        await ensure_indexes_and_catalogue(client)
        print('Kitchen Mate indexes and catalogue ready')
    finally:
        client.close()

if __name__ == '__main__':
    asyncio.run(main())
