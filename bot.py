import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ===== CONFIG (Filled) =====
API_ID = 28039161
API_HASH = "f20b118b4eb69d28a16d25e516692fd9"
BOT_TOKEN = "8388532471:AAGAJKMxZ_S6Dn-x4hDKx7o90vTuzxqL0pA"
FORCE_CHANNEL = "@FRIEND_MOVIES"
OLD_BOT = "@DARSHAN_Kannada_Movies_bot"

app = Client("FriendMovieBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

async def is_subscribed(user_id: int) -> bool:
    try:
        member = await app.get_chat_member(FORCE_CHANNEL, user_id)
        return member.status != "left"
    except Exception as e:
        return False

@app.on_message(filters.private & filters.command("start"))
async def start(client, message):
    if not await is_subscribed(message.from_user.id):
        await message.reply(
            "❌ Join " + FORCE_CHANNEL + " to continue!",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Join Channel", url="https://t.me/" + FORCE_CHANNEL[1:])]])
        )
        return
    await message.reply("✅ Welcome! Send any movie name to search.")

@app.on_message(filters.private & ~filters.command)
async def search(client, message):
    if not await is_subscribed(message.from_user.id):
        await message.reply("❌ Join " + FORCE_CHANNEL + " to continue!")
        return

    try:
        # Send the query to the old bot
        sent = await app.send_message(OLD_BOT, message.text)
    except Exception as e:
        await message.reply("⚠️ Failed to contact old bot. Make sure the old bot is reachable.")
        return

    # Wait up to 20 seconds for a reply from the old bot
    reply_text = None
    for _ in range(20):
        await asyncio.sleep(1)
        try:
            history = await app.get_chat_history(OLD_BOT, limit=5)
        except Exception:
            history = []
        for m in history:
            if m.text and m.text != message.text:
                reply_text = m.text
                break
        if reply_text:
            break

    if not reply_text:
        await message.reply("⚠️ No response from old bot. Try again later.")
        return

    await message.reply(reply_text)

if __name__ == '__main__':
    app.run()
