from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

from deep_translator import GoogleTranslator

TOKEN = "8756274526:AAGYQkFU2RP0irclv5pjkdivdWPjh48o3zM"


async def start(update: Update,
                context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "سلام 👋 ربات فعال شد."
    )


async def translate_text(update: Update,
                         context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    try:

        await update.message.reply_text(
            "⏳ در حال ترجمه..."
        )

        is_persian = any(
            '\u0600' <= ch <= '\u06FF'
            for ch in text
        )

        if is_persian:

            translated = GoogleTranslator(
                source='fa',
                target='en'
            ).translate(text)

            await update.message.reply_text(
                f"🇬🇧 {translated}"
            )

        else:

            translated = GoogleTranslator(
                source='en',
                target='fa'
            ).translate(text)

            await update.message.reply_text(
                f"🇮🇷 {translated}"
            )

    except Exception as e:

        print(e)

        await update.message.reply_text(
            "❌ خطا در اتصال اینترنت یا VPN"
        )


def main():

    app = (
        Application.builder()
        .token(TOKEN)
        .connect_timeout(30)
        .read_timeout(30)
        .write_timeout(30)
        .pool_timeout(30)
        .build()
    )

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            translate_text
        )
    )

    print("Bot Started")

    app.run_polling(
        timeout=30,
        drop_pending_updates=True
    )


if __name__ == "__main__":
    main()