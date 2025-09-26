from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "6265407112:AAFjFVI_yhfDk0oMXxrC6Y3ngskAoa3iq-I"
ADMIN_ID = 5279009714

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Salom! Bu aloqa bot. Menga xabaringizni yuboring.")

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text
    msg = f"📩 Yangi xabar:\n\n👤 {user.first_name} ({user.id})\n\n{text}"
    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)

async def reply_from_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id == ADMIN_ID:
        try:
            args = update.message.text.split(" ", 2)
            user_id = int(args[1])
            message = args[2]
            await context.bot.send_message(chat_id=user_id, text=message)
            await update.message.reply_text("✅ Foydalanuvchiga yuborildi")
        except:
            await update.message.reply_text("❌ Foydalanish: /reply user_id matn")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reply", reply_from_admin))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_admin))
    print("🤖 Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
