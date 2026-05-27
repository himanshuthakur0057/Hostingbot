from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import os

API_ID = int(os.getenv("34661526"))
API_HASH = os.getenv("c0dda49dd540904473f3865a331da48c")
BOT_TOKEN = os.getenv("8777384872:AAGQJpMkH8DMaPd8Fd1rrSZlPGsHTiJlij4")

OWNER_ID = 8162909171

bot = Client(
    "hostingbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

START_BTN = InlineKeyboardMarkup([
    [
        InlineKeyboardButton("📂 My Files", callback_data="files"),
        InlineKeyboardButton("📊 Status", callback_data="status")
    ],
    [
        InlineKeyboardButton("📢 Broadcast", callback_data="broadcast")
    ]
])

def save_user(user_id):

    if not os.path.exists("users.txt"):
        open("users.txt", "w").close()

    with open("users.txt", "r") as f:
        users = f.read().splitlines()

    if str(user_id) not in users:
        with open("users.txt", "a") as f:
            f.write(f"{user_id}\n")

@bot.on_message(filters.command("start"))
async def start(client, message):

    save_user(message.from_user.id)

    await message.reply_text(
        "✅ Hosting Bot Online",
        reply_markup=START_BTN
    )

@bot.on_message(filters.document)
async def upload_file(client, message):

    user_id = message.from_user.id

    folder = f"users/{user_id}"

    os.makedirs(folder, exist_ok=True)

    file_path = await message.download(
        file_name=f"{folder}/"
    )

    await message.reply_text(
        f"✅ File Uploaded\n\n{file_path}"
    )

@bot.on_message(filters.command("broadcast"))
async def broadcast(client, message):

    if message.from_user.id != OWNER_ID:
        return await message.reply_text(
            "❌ Only Owner Can Broadcast"
        )

    text = message.text.split(None, 1)

    if len(text) < 2:
        return await message.reply_text(
            "Use:\n/broadcast hello"
        )

    msg = text[1]

    if not os.path.exists("users.txt"):
        return await message.reply_text(
            "No Users"
        )

    total = 0

    with open("users.txt", "r") as f:
        users = f.read().splitlines()

    for user in users:

        try:
            await client.send_message(
                int(user),
                msg
            )

            total += 1

        except:
            pass

    await message.reply_text(
        f"✅ Broadcast Sent\n\nUsers: {total}"
    )

@bot.on_callback_query()
async def callbacks(client, query):

    if query.data == "status":

        await query.message.reply_text(
            "🟢 Bot Online"
        )

    elif query.data == "files":

        user_id = query.from_user.id

        folder = f"users/{user_id}"

        if not os.path.exists(folder):

            return await query.message.reply_text(
                "No Files"
            )

        files = "\n".join(
            os.listdir(folder)
        )

        await query.message.reply_text(
            f"📂 Your Files:\n\n{files}"
        )

    elif query.data == "broadcast":

        await query.message.reply_text(
            "Use:\n/broadcast hello"
        )

print("Bot Started")

bot.run()