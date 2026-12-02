import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🌸 Saytimizga kirish", callback_data="site")],
        [InlineKeyboardButton("😂 Kulgili gaplar", callback_data="fun")],
        [InlineKeyboardButton("🤖 Bot haqida", callback_data="about")]
    ]

    await update.message.reply_text(
        "Assalomu alaykum! 🌸\n"
        "Men RAYHONA AI botman!\n"
        "Sizga yordam berishga tayyorman.\n\n"
        "Quyidagilardan birini tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "site":
        await query.message.reply_text(
            "🌸 Bizning birinchi loyihamiz:\n"
            "https://t.me/mening_yutuqlarim_1/14"
        )

    elif query.data == "fun":
        await query.message.reply_text(
            "😂 Kayfiyatingiz tushmasin!\n"
            "Telefoningiz aqlli, lekin siz undan ham aqllisiz! 😁"
        )

    elif query.data == "about":
        await query.message.reply_text(
            "🤖 RAYHONA AI 2026\n"
            "Rayhona tomonidan yaratilgan bot!\n"
            "Bu hali boshlanishi. Oldinda katta rejalar bor! ❤️"
        )

def main():
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN topilmadi!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("Rayhona
