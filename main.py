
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

keyboard = [
    ["📱 Каталог товаров", "💰 Как заказать"],
    ["🚚 Доставка СДЭК", "👨‍💼 Связаться с менеджером"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Добро пожаловать в iVANTA STORE! 🍏\n\n"
        "Магазин техники Apple.\n"
        "Актуальный ассортимент и цены — в нашем каталоге.\n\n"
        "Выберите нужный раздел:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    choice = update.message.text

    if choice == "📱 Каталог товаров":
        answer = "📱 Каталог iVANTA STORE\n\nДля подбора модели и актуальной цены напишите менеджеру."

    elif choice == "💰 Как заказать":
        answer = "💰 Оформление заказа происходит через менеджера."

    elif choice == "🚚 Доставка СДЭК":
        answer = "🚚 Отправляем заказы по России через СДЭК. Условия и сроки уточняйте у менеджера."

    elif choice == "👨‍💼 Связаться с менеджером":
                    answer = "👨‍💼 Наш менеджер iVANTA STORE: https://t.me/iVANTA_MANAGER"

    else:
        answer = "Выберите раздел в меню ниже."

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не задан")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))
    app.run_polling()

if __name__ == "__main__":
    main()
