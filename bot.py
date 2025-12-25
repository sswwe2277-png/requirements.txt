import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# قراءة التوكن من متغيرات الاستضافة
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("❌ BOT_TOKEN غير موجود في متغيرات الاستضافة")

questions = [
    "هل تفضل الزواج عن حب أم تقليدي؟",
    "هل تعتبر الصراحة أهم شيء في الزواج؟",
    "هل أنت مستعد/ة لتحمل المسؤولية؟",
    "هل تفضل العائلة الكبيرة أم الصغيرة؟",
    "هل تؤمن بالحوار لحل المشاكل الزوجية؟"
]

answers = ["نعم", "لا", "مش متأكد"]

user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data[user_id] = {"q": 0, "score": 0}

    keyboard = ReplyKeyboardMarkup([answers], resize_keyboard=True)
    await update.message.reply_text(
        "💍 مرحباً بك في اختبار الزواج!\n\n" + questions[0],
        reply_markup=keyboard
    )

async def handle_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in user_data:
        return

    answer = update.message.text

    if answer == "نعم":
        user_data[user_id]["score"] += 2
    elif answer == "مش متأكد":
        user_data[user_id]["score"] += 1

    user_data[user_id]["q"] += 1
    q_index = user_data[user_id]["q"]

    if q_index < len(questions):
        await update.message.reply_text(questions[q_index])
    else:
        score = user_data[user_id]["score"]

        if score >= 8:
            result = "💖 نتيجتك ممتازة – جاهز/ة للزواج!"
        elif score >= 5:
            result = "🙂 نتيجتك جيدة – تحتاج بعض التحسين."
        else:
            result = "🤔 تحتاج تفكير أكثر قبل الزواج."

        await update.message.reply_text(f"✅ انتهى الاختبار\n\n{result}")
        del user_data[user_id]

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_answer))
    app.run_polling()

if __name__ == "__main__":
    main()
