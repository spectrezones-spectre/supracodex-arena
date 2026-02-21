"""
Claviers Inline pour SupraCodex Arena.
Gestion anti double-clic via callback data unique.
"""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def build_start_timer_keyboard():
    keyboard = [
        [InlineKeyboardButton("🚀 DÉMARRER", callback_data='start_timer')]
    ]
    return InlineKeyboardMarkup(keyboard)

def build_pagination_keyboard(page: int):
    keyboard = [
        [
            InlineKeyboardButton("⬅️", callback_data=f"admin_prev{page}"),
            InlineKeyboardButton("➡️", callback_data=f"admin_prev{page}")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)