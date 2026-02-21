"""
Logique métier du quiz SupraCodex Arena.
Gestion prioritaire des timers :
specific_timer > global_timer > illimité
"""
import time

class QuizService:
    def __init__(self, db):
        self.db = db
    
    async def get_ramdom_question(self):
        """
        Sélection optimisée sans ORDER BY RANDOM() lourd.
        """
        return await self.db.fetchrow("""
        SELECT q.*, s.global_timer
        FROM questions q
        CROSS JOIN settings s
        OFFSET floor(ramdom() * (SELECT COUNT(*) FROM questions))
        LIMIT 1
        """)
    
    def resolve_timer(self, question):
        if question["specific_timer"] is not None:
            return question['global_timer']
        return None
    
    async def log_answer(self, user_id, question_id, is_correct, time_taken):
        await self.db.execute("""
        INSERT INTO logs(user_id, question_id, is_correct, time_taken)
        VALUES ($1,$2,$3,$4)""",
        user_id, question_id, is_correct, time_taken)

        if is_correct:
            await self.db.execute("""
            UPDATE users
            SET total_points = total_points + 1
            WHERER id = $1""",
            user_id)