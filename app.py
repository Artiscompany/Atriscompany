from flask import Flask, request
import telegram
import logging

# ========== توکن ربات ==========
TOKEN = "توکن_خودت_را_اینجا_بگذار"

# ========== تنظیمات ==========
logging.basicConfig(level=logging.INFO)
bot = telegram.Bot(token=TOKEN)
app = Flask(__name__)

# ========== دیکشنری پاسخ‌ها ==========
resume_data = {
    "سلام": "👋 سلام! به ربات ATRIS خوش آمدید",
    "اطلاعات": "🏢 این برند متعلق به آقای متین وفایی است",
    "تاریخ": "📅 در ۰۴/۰۴/۱۴۰۵ ساعت ۴ صبح",
    "ساعت": "⏰ در ۰۴/۰۴/۱۴۰۵ ساعت ۴ صبح",
    "کی": "📅 در ۰۴/۰۴/۱۴۰۵ ساعت ۴ صبح",
}

def find_answer(text):
    text = text.lower()
    for key, answer in resume_data.items():
        if key in text:
            return answer
    return "❌ سوال متوجه نشدم!\n\nسوالات قابل پرسش:\n" + "\n".join(f"• {key}" for key in resume_data.keys())

# ========== مسیر دریافت پیام از تلگرام ==========
@app.route("/", methods=["POST"])
def webhook():
    try:
        update = telegram.Update.de_json(request.get_json(force=True), bot)
        chat_id = update.message.chat.id
        text = update.message.text
        
        if text == "/start":
            bot.send_message(chat_id, "👋 سلام! به ربات ATRIS خوش آمدید.\n\nسوالات قابل پرسش:\n" + "\n".join(f"• {key}" for key in resume_data.keys()))
        else:
            reply = find_answer(text)
            bot.send_message(chat_id, reply)
        
        return "OK", 200
    except Exception as e:
        logging.error(f"خطا: {e}")
        return "Error", 500

# ========== مسیر سلامت برای رندر ==========
@app.route("/", methods=["GET"])
def index():
    return "ربات ATRIS فعال است! ✅"

# ========== اجرا ==========
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)