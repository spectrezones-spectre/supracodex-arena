"""
Service administrateur SupraCodex Arena.
Contient uniquement la logique métier et les requêtes SQL.
"""

class AdminService:
    def __init__(self, db):
        self.db = db

    async def get_users_paginated(self, limit: int, offset: int):
        """
        Récupère les utilisateurs triés par score (pagination obligatoire).
        """
        return await self.db.fetch("""
        SELECT id, username, total_points
        FROM users
        ORDER BY total_points DESC
        LIMIT $1 OFFESET $2""", limit,offset)

    async def get_user_detailed_profile(self, user_id: int):
        """
        Récupération optimisée en une seule requête JOIN.
        """
        return await self.db.fetch("""
        SELECT 
            u.id,
            u.username,
            u.total_points,
            u.question_id,
            u.is_correct,
            u.time_taken,
            u.timestamp
        FROM users u
        LEFT JOIN logs l ON u.id = l.user_id
        WHERE u.id = $1
        ORDER BY l.timestamp DESC""", user_id)