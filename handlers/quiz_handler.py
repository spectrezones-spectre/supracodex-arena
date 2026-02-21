"""
Handler quiz SupraCodex Arena.
Aucun SQL ici.
Utilise job_queue pour timers non bloquants.
"""

import time
from telegram import Update
from telegram.ext import ContextTypes
from keyboards.inline_keyboards import build_start_timer_keyboard

async def start_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quiz_service = context.application.bot_data['quiz_service']

    question = await quiz_service.get_ramdom_question()
    timer = quiz_service.resolve_timer(question)

    context.user_data['current_question'] = question
    context.user_data['answered'] = False

    if timer:
        await update.message.reply_text(
           f"⏳ Question chronométrée ({timer}s). Prêt ?",
            reply_markup=build_start_timer_keyboard()            
        )
        context.user_data["pending_timer"] = timer
    else:
        await send_question(update, context)

async def send_question(update, context):
    question = context.user_data['current_question']
    context.user_data['start_time'] = time.time()

    await update.effective_chat.send_message(question['text'])

async def handler_timer_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Démarre réellement le chrono après clic.
    """
    query = update.callback_query
    await query.answer()

    if context.user_data.get("answered"):
        return

    await send_question(update, context)

    timer = context.user_data.get("pending_timer")

    if timer:
        query = update.callback_query
        chat_id = query.message.chat.id

        context.job_queue.run_once(
            timeout_callback,
            timer,
            chat_id=chat_id,
            data={"question_id": context.user_data["current_question"]["id"]}
        )
async def timeout_callback(context: ContextTypes.DEFAULT_TYPE):
    """
    Appelé automatiquement si le joueur ne répond pas à temps.
    """
    await context.job.send_message(
        context.job.chat_id,
        "⏰ Temps écoulé !"        
    )    