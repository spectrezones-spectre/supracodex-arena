"""
Dashboard admin sécurisé SupraCodex Arena.
Protection stricte via TELEGRAM_ADMIN_ID.
"""

from telegram import Update
from telegram.ext import ContextTypes
from config import TELEGRAM_ADMIN_ID
from keyboards.inline_keyboards import build_pagination_keyboard


async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != TELEGRAM_ADMIN_ID:
        return

    context.user_data["admin_page"] = 0
    await show_users(update, context, 0)


async def show_users(update, context, page: int):
    admin_service = context.application.bot_data["admin_service"]

    limit = 20
    offset = page * limit

    users = await admin_service.get_users_paginated(limit, offset)

    text = "📊 Classement SupraCodex Arena\n\n"

    for user in users:
        text += f"{user['username']} — {user['total_points']} pts\n"

    await update.message.reply_text(
        text,
        reply_markup=build_pagination_keyboard(page)
    )