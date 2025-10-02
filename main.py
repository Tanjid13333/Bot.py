from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# BotFather থেকে Token বসাও
TOKEN = "8436901531:AAEc6wO2bRbydPNoahZh3pv5TSiHIkAk5rw"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    caption_text = (
        "🔥 ফ্রি + প্রিমিয়াম মেয়েদের লাইভ ভিডিও কল, ভাইরাল 18+ ভিডিও, এবং সিক্রেট শো — এক ক্লিকে!\n\n"
        "👇 নিচে ক্লিক করে আমাদের সব হট 18+ গ্রুপে এক্সেস নিন:\n\n"
        "🔗 Premium Content  : https://t.me/+jjzebUaXL81jN2M1\n\n"
        "🔗 HUNTER ZONE : https://t.me/+wDWxAgrsTts3N2Fl \n\n"
        "🔗 𝐑𝐄𝐃 ZONE : https://t.me/+qgXbagiJmfk0MjU1\n\n"
        "🔥 Miss করলে অনেক কিছু মিস করবেন!\n")

    # ছবি + ক্যাপশন পাঠানো
    await update.message.reply_photo(
        photo="https://ibb.co.com/xqRNY3SY",  # এখানে তোমার ছবির লিঙ্ক দাও
        caption=caption_text,
        parse_mode="HTML")


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()


if __name__ == "__main__":
    main()
