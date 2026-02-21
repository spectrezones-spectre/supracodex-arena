"""
Point d’entrée principal de SupraCodex Arena.
Version webhook propre et fonctionnelle.
"""

import asyncio
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
)

from config import BOT_TOKEN, WEBHOOK_BASE_URL
from database.db import DatabaseManager
from services.quiz_service import QuizService
from services.admin_service import AdminService
from handlers.start_hanlder import start
from handlers.quiz_handler import start_quiz, handler_timer_start
from handlers.admin_handler import admin_panel


async def main():
    """
    Initialise la base de données,
    les services et les handlers.
    """

    # 1️⃣ Connexion DB
    db = DatabaseManager()
    await db.connect()

    # 2️⃣ Création application Telegram
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # 3️⃣ Injection des services (Dependency Injection propre)
    app.bot_data["db"] = db
    app.bot_data["quiz_service"] = QuizService(db)
    app.bot_data["admin_service"] = AdminService(db)

    # 4️⃣ Handlers commandes
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", start_quiz))
    app.add_handler(CommandHandler("admin", admin_panel))

    # 5️⃣ Handler boutons inline (timer start)
    app.add_handler(
        CallbackQueryHandler(handler_timer_start, pattern="^start_timer$")
    )

    # 6️⃣ Configuration Webhook
    await app.bot.set_webhook(f"{WEBHOOK_BASE_URL}/{BOT_TOKEN}")

    await app.run_webhook(
        listen="0.0.0.0",
        port=10000,
        webhook_url=f"{WEBHOOK_BASE_URL}/{BOT_TOKEN}",
    )


if __name__ == "__main__":
    asyncio.run(main())