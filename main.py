import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# Load token from .env file
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

TRIGGER_WORD = "/trailer"

# Choose one: "text", "photo", "video"
SEND_TYPE = "photo"

TEXT_MESSAGE = """
🚛 Trailer PTI Required

Please send clear PTI pictures/videos of the trailer before pickup.

Check:
- Trailer body damage
- Tires and lights
- Brakes and ABS
- Air/oil leaks
- License plate, registration, and inspection
- BOL pickup/delivery/weight
"""

PHOTO_PATH = "Trailer.jpg"
VIDEO_PATH = "trailer_video.mp4"

CAPTION = "Please follow the trailer PTI instructions carefully."


async def trailer_trigger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message

    if not message or not message.text:
        return

    if TRIGGER_WORD.lower() not in message.text.lower():
        return

    chat_id = update.effective_chat.id

    if SEND_TYPE == "text":
        await context.bot.send_message(
            chat_id=chat_id,
            text=TEXT_MESSAGE
        )

    elif SEND_TYPE == "photo":
        with open(PHOTO_PATH, "rb") as photo:
            await context.bot.send_photo(
                chat_id=chat_id,
                photo=photo,
                caption=CAPTION
            )

    elif SEND_TYPE == "video":
        with open(VIDEO_PATH, "rb") as video:
            await context.bot.send_video(
                chat_id=chat_id,
                video=video,
                caption=CAPTION
            )

    else:
        await context.bot.send_message(
            chat_id=chat_id,
            text="Bot error: SEND_TYPE must be text, photo, or video."
        )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found. Please add it inside your .env file.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT, trailer_trigger))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()