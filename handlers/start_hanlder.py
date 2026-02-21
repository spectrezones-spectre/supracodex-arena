"""
Handler /start de SupraCodex Arena.
"""

from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    first_name = user.first_name if user.first_name else user.full_name

    welcome_message = (
            f"🎓 **Bienvenue {first_name} dans SupraCodex Arena**\n\n"
            "🏆 Testez vos connaissances, gagnez des points et "
            "grimpez dans le classement mondial !\n\n"
            
            "🕹 **Commandes disponibles :**\n"
            "🔹 /quiz - Lancer un défi\n"
            "🔹 /rank - Voir ton classement\n"
            "🔹 /stats - Tes performances"
            "🔹 /help - Aide"
        )

    await update.message.reply_text(
        text=welcome_message,
        parse_mode="Markdown"
    )
