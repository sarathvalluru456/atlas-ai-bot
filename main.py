import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from ai import ask_ai
from finance import market_brief, stock_price
from memory import remember, recall

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

WELCOME = """
👋 Hi! I’m Atlas AI, your financial assistant.

I can help with:
• Market briefings
• Company research
• Earnings summaries
• Investment comparisons
• Meeting preparation

Tell me what role best describes you (Investor, Analyst, Founder, Student, etc.) and which companies or sectors you follow.
"""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    lower = text.lower()

    if lower in ["hi", "hello", "start"]:
        await update.message.reply_text(WELCOME)
        return

    if "market brief" in lower or "market update" in lower:
        await update.message.reply_text(market_brief())
        return

    if lower.startswith("price "):
        symbol = text.split(" ", 1)[1].strip()
        await update.message.reply_text(stock_price(symbol))
        return

    if "remember that i track" in lower:
        company = text.split("track", 1)[1].strip()
        remember(user_id, company)
        await update.message.reply_text(f"Got it. I’ll remember that you track {company}.")
        return

    memory = recall(user_id)
    history = f"User tracks: {memory}" if memory else ""

    reply = ask_ai(text, history)

    if len(reply) > 4000:
        reply = reply[:3900] + "..."

    await update.message.reply_text(reply)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Atlas AI Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()