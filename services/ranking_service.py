"""
Service de classement compétitif SupraCodex Arena.
"""

class RankingService:
    def __init__(self, db):
        self.db = db
    
    async def get_top_players(self, limit=20, offset=0):
        return await self.db.fetch("""
        SELECT id, username, total_points
        FROM users
        ORDER BY total_points DESC
        LIMIT $1 OFFSET $2 """, limit, offset)
    
    async def get_user_rank(self, user_id):
        return await self.db.fetchrow("""
        SELECT rank FROM (
            SELECT id,
            RANK() OVER (ORDER BY total_points DESC) as rank
            FROM users
        ) ranked
        WHERE id = $1""", user_id)
    