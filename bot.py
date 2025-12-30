from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.error import BadRequest

TOKEN = "7638096178:AAHIGcXD08R2MDTo2WTFi6AEnapHWw5ljWU"
CHANNEL_USERNAME = "@downloadserial11"  # آیدی کانال

# فیلم تست (بعداً عوض می‌کنیم)
MOVIES = {
    "mo_be_mo_ep1": {
        "title": "مو به مو | قسمت ۱",
        "qualities": {
            "480p": "FILE_ID_480",
            "720p": "FILE_ID_720",
            "1080p": "FILE_ID_1080"
        }
    }
}

#MOVIES = {
#    "testmovie": {
#        "title": "Test Movie (2025)",
#        "qualities": {
#            "480p": "FILE_ID_480",
#            "720p": "BAACAgQAAxkBAAMNaVEffVTHhA7XnTWh9VwnL6IOUrsAAsUZAAJ0zohSDPmm48Jhs2I2BA",
#            "1080p": "FILE_ID_1080"
#       }
#    }
#}


async def is_member(bot, user_id):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except BadRequest:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    args = context.args

    if not await is_member(context.bot, user.id):
        await update.message.reply_text(
            f"❌ برای دانلود باید عضو کانال باشید:\n{CHANNEL_USERNAME}"
        )
        return

    if not args:
        await update.message.reply_text("لینک دانلود نامعتبر است.")
        return

    code = args[0].strip()
    movie = MOVIES.get(code)

    if not movie:
        await update.message.reply_text("فیلم پیدا نشد.")
        return

    keyboard = []
    for q in movie["qualities"]:
        keyboard.append([
            InlineKeyboardButton(q, callback_data=f"{code}|{q}")
        ])

    await update.message.reply_text(
        f"🎬 {movie['title']}\nکیفیت مورد نظر را انتخاب کنید:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def send_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    code, quality = query.data.split("|")
    movie = MOVIES[code]
    file_id = movie["qualities"][quality]

    await query.message.reply_video(
        video=file_id,
        caption=f"🎬 {movie['title']}\n🎞 Quality: {quality}"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(send_movie))

app.run_polling()
