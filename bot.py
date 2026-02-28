from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "PASTE_YOUR_NEW_TOKEN_HERE"
OPERATORS = [6876281483]

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Здравствуйте! 👋\n\n"
        "Это служба технической поддержки.\n"
        "Опишите вашу проблему, и оператор скоро ответит."
    )

# Обработка сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    # Если пишет оператор — игнорируем (он должен отвечать reply)
    if user.id in OPERATORS:
        return

    text = update.message.text

    # Пересылаем оператору
    for operator_id in OPERATORS:
        await context.bot.send_message(
            chat_id=operator_id,
            text=(
                f"📩 Новое сообщение!\n\n"
                f"👤 ID: {user.id}\n"
                f"🔹 Username: @{user.username}\n\n"
                f"💬 Сообщение:\n{text}"
            )
        )

    await update.message.reply_text("✅ Ваше сообщение отправлено оператору.")

# Ответ оператора
async def operator_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    if user.id not in OPERATORS:
        return

    if update.message.reply_to_message:
        original_text = update.message.reply_to_message.text

        # Ищем ID пользователя в тексте
        if "ID:" in original_text:
            user_id = int(original_text.split("ID: ")[1].split("\n")[0])

            await context.bot.send_message(
                chat_id=user_id,
                text=f"👨‍💻 Ответ оператора:\n\n{update.message.text}"
            )

async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.TEXT & filters.REPLY, operator_reply))

    print("Бот запущен...")
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
