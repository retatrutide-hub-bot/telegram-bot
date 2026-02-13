import os
from telegram.ext import ApplicationBuilder
from apscheduler.schedulers.asyncio import AsyncIOScheduler

TOKEN = os.getenv("BOT_TOKEN")

# Your channel username
CHANNEL_USERNAME = "@retatrutidepensuk"

# We will replace this with real group ID in next step
GROUP_CHAT_ID = -1000000000000  

MESSAGE = """
Reminder:

All official links are pinned at the top of the channel.

If you are new, please review the pinned message first.

For questions, join the discussion group:
👉 @buyretauk
"""

async def send_scheduled_message(bot):
    await bot.send_message(chat_id=CHANNEL_USERNAME, text=MESSAGE)
    await bot.send_message(chat_id=GROUP_CHAT_ID, text=MESSAGE)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        send_scheduled_message,
        "interval",
        days=3,
        args=[app.bot],
    )
    scheduler.start()
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
