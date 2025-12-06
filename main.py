import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")
ALLOWED_USER_ID = int(os.getenv("TELEGRAM_USER_ID"))

USER_HOME = os.path.expanduser("~")
DESKTOP_PATH = os.path.join(USER_HOME, "Desktop")
DOWNLOADS_PATH = os.path.join(USER_HOME, "Downloads", "FromPhone")

os.makedirs(DOWNLOADS_PATH, exist_ok=True)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def restricted_access(update: Update) -> bool:
    if update.effective_user.id != ALLOWED_USER_ID:
        await update.message.reply_text("⛔ Access Denied: You are not authorized to use this bot.")
        return False
    return True

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await restricted_access(update):
        return

    text_content = update.message.text
    file_path = os.path.join(DESKTOP_PATH, "notes.txt")

    try:
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"{text_content}\n")
        
        await update.message.reply_text("✅ Note saved to Desktop/notes.txt")
        print(f"Saved note: {text_content[:20]}...")
    except Exception as e:
        await update.message.reply_text(f"❌ Error saving note: {e}")

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await restricted_access(update):
        return

    if update.message.document:
        file_id = update.message.document.file_id
        file_name = update.message.document.file_name
    elif update.message.photo:
        file_id = update.message.photo[-1].file_id
        file_name = f"photo_{update.message.photo[-1].file_unique_id}.jpg"
    else:
        return

    try:
        new_file = await context.bot.get_file(file_id)
        save_path = os.path.join(DOWNLOADS_PATH, file_name)
        
        await new_file.download_to_drive(save_path)
        
        await update.message.reply_text(f"✅ Saved to Downloads/FromPhone/{file_name}")
        print(f"Downloaded: {file_name}")
    except Exception as e:
        await update.message.reply_text(f"❌ Error downloading file: {e}")

if __name__ == '__main__':
    print("Bot is running...")
    
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_text))
    
    application.add_handler(MessageHandler(filters.Document.ALL | filters.PHOTO, handle_file))

    application.run_polling()