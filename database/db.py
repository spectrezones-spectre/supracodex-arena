"""
Gestion centralisée de la base PostgreSQL.
Aucune requête SQL ne doit apparaître ailleurs.
"""
import asyncpg
from config import DATABASE_URL

class DatabaseManager:
    def __init__(self):
        self.pool = None
    
    async def connect(self):
        """
        Initialise un pool de connexions haute performance.
        """
        self.pool = await asyncpg.create_pool(
            DATABASE_URL,
            min_size=5,
            max_size=40
        )
    
    async def fetch(self, query: str, *args):
        async with self.pool.acquire() as conn:
            return await conn.fetch(query, *args)
        
    async def fetchrow(self, query: str, *args):
        async with self.pool.acquire() as conn:
            return await conn.fetchrow(query, *args)
        
    async def execute(self, query: str, *args):
        async with self.pool.acquire() as conn:
            return await conn.execute(query, *args)