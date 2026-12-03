
import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["Salom", "Yordam"],
        ["Obuna"]
    ]
    markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Assalomu alaykum! AXROR_BOT ga xush kelibsiz! 😊",
        reply_markup=markup
    )

async def javob(update: Update, context: ContextTypes.DEFAULT_TYPE):
    xabar = update.message.text.lower()

    if "salom" in xabar:
        matn = "Va alaykum assalom! 😊"
    elif "yordam" in xabar:
        matn = "Sizga qanday yordam bera olaman?"
    elif "obuna" in xabar:
        matn = "Obuna bo‘lish xizmati tez orada!"
    else:
        matn = "Xabaringiz uchun rahmat! 😊"

    await update.message.reply_text(matn)

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, javob))
    app.run_polling()

if __name__ == "__main__":
    main()
