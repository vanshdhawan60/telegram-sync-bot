# 📂 Personal Telegram File Sync Bot

A lightweight, automated background tool that turns Telegram into a bridge between my phone and my computer.

## 🚀 What it does
Instead of emailing files to myself or using cables, I simply send messages to this bot.
- **📝 Text Messages:** Automatically appended to `Desktop/notes.txt` with a timestamp.
- **📸 Photos & 📄 Documents:** Automatically downloaded to `Downloads/FromPhone/`.
- **🔒 Security:** The bot includes a "Whitelist" check. It ignores all messages unless they originate from my specific Telegram User ID.

## 🛠 Tech Stack
- **Python 3.13**
- **python-telegram-bot** (v20+ Asynchronous)
- **python-dotenv** (For environment variable security)

## ⚙️ Setup
1. Clone the repo.
2. Create a virtual environment: `python3 -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file with your `TELEGRAM_TOKEN` and `TELEGRAM_USER_ID`.
5. Run the bot: `./venv/bin/python main.py`