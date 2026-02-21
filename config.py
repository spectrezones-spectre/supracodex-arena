"""
Configuration centrale de SupraCodex Arena.
Toutes les variables sensibles sont chargées depuis l'environnement.
"""
import os
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
TELEGRAM_ADMIN_ID = int(os.getenv('TELEGRAM_ADMIN_ID'))
WEBHOOK_BASE_URL = os.getenv('WEBHOOK_BASE_URL')

if not BOT_TOKEN or not DATABASE_URL or not WEBHOOK_BASE_URL:
    raise ValueError("Varaibles d'environnement manquantes .")