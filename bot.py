import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from config import TELEGRAM_TOKEN
from sender import send_message
from data.market_scraper import get_market_summary
from data.news_scraper import get_latest_important_news
from ai.ai_engine import generate_ai_opening, generate_ai_closing

# ============================
#   LOGGING
# ============================
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)


# ============================
#   /start
# ============================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🦊 *Tilki TR* — Türkiye Piyasa Asistanı\n\n"
        "Komutlar:\n"
        "/piyasa → Anlık piyasa özeti\n"
        "/haber → En önemli son haberi getir\n"
        "/acilis → 09:30 açılış AI yorumu\n"
        "/kapanis → 18:30 kapanış AI yorumu\n"
        "/alarm <HISSE> <FIYAT> → Fiyat alarmı\n"
    )
    await send_message(update, message)


# ============================
#   /piyasa
# ============================
async def piyasa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    summary = get_market_summary()
    await send_message(update, summary)


# ============================
#   /haber
# ============================
async def haber(update: Update, context: ContextTypes.DEFAULT_TYPE):
    news_text = get_latest_important_news()
    await send_message(update, news_text)


# ============================
#   /acilis
# ============================
async def acilis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ai_text = generate_ai_opening()
    await send_message(update, ai_text)


# ============================
#   /kapanis
# ============================
async def kapanis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ai_text = generate_ai_closing()
    await send_message(update, ai_text)


# ============================
#   APPLICATION START
# ============================
def run_bot():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("piyasa", piyasa))
    app.add_handler(CommandHandler("haber", haber))
    app.add_handler(CommandHandler("acilis", acilis))
    app.add_handler(CommandHandler("kapanis", kapanis))

    logger.info("Tilki TR bot çalışıyor...")
    app.run_polling()


if __name__ == "__main__":
    run_bot()
