# -*- coding: utf-8 -*-
"""Telegram-бот. Запуск: BOT_TOKEN=ваш_токен python telegram_bot.py"""
import logging
import os

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from bot import answer

logging.basicConfig(
    format="%(asctime)s — %(name)s — %(levelname)s — %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)

HELP_TEXT = (
    "Доступные команды:\n"
    "/help — этот список\n"
    "время — текущее время\n"
    "посчитай <выражение> — калькулятор, например: посчитай 2+2*10\n"
    "анекдот — случайная шутка\n"
    "пока — попрощаться"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Приветствие по команде /start."""
    await update.message.reply_text(
        "Привет! Я простой чат-бот. Напишите /help, чтобы увидеть список команд."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Список команд по /help."""
    await update.message.reply_text(HELP_TEXT)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отвечает на любое обычное сообщение через общую логику bot.answer()."""
    await update.message.reply_text(answer(update.message.text))


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Логирует ошибки, чтобы бот не падал молча."""
    logging.error("Ошибка при обработке апдейта: %s", context.error)


def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit(
            "Не задан токен бота.\n"
            "1. Получите токен у @BotFather в Telegram.\n"
            "2. Запустите: BOT_TOKEN=ваш_токен python telegram_bot.py"
        )

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_error_handler(on_error)

    print("Бот запущен. Остановить: Ctrl+C")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
