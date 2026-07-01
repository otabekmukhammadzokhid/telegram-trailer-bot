import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# Load token from .env file
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# ======================
# TRAILER CONFIG
# ======================

TRAILER_TRIGGER = "/trailer"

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


# ======================
# POLL CONFIG
# ======================

POLL_TRIGGER = "/poll"

POLL_QUESTION = "All good?"

POLL_OPTIONS = [
    "tire",
    "light",
    "something"
]

# False = Show who voted
# True = Anonymous poll
IS_ANONYMOUS = False

# True = voters can choose multiple options
ALLOW_MULTIPLE_ANSWERS = True


# ======================
# BOT LOGIC
# ======================

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message

    if not message or not message.text:
        return

    text = message.text.lower()
    chat_id = update.effective_chat.id

    # /trailer trigger
    if TRAILER_TRIGGER.lower() in text:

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

    # /poll trigger
    if POLL_TRIGGER.lower() in text:
        await context.bot.send_poll(
            chat_id=chat_id,
            question=POLL_QUESTION,
            options=POLL_OPTIONS,
            is_anonymous=IS_ANONYMOUS,
            allows_multiple_answers=ALLOW_MULTIPLE_ANSWERS
        )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found. Please add it inside your .env file.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT, message_handler))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()