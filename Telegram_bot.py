import telebot
from telebot import types
import time
from flask import Flask
from threading import Thread

# --- 1. جزء الخدعة (سيرفر وهمي) ---
app = Flask('')

@app.route('/')
def home():
    return "I am alive! The Bot is running."

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# --- 2. إعدادات البوت ---
TOKEN = "حط_التوكن_هنا" # <--- متنساش تحط التوكن بتاعك

bot = telebot.TeleBot(TOKEN, threaded=False)

GRADING_SCALE = {
    "A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0,
    "B-": 2.7, "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "F": 0.0
}

user_data = {}

# --- دوال البوت العادية ---
def get_user_subjects(chat_id):
    if chat_id not in user_data:
        user_data[chat_id] = [
            {"name": "Ortho PT", "hours": 4.0, "grade": None},
            {"name": "Trauma PT", "hours": 4.0, "grade": None}
        ]
    return user_data[chat_id]

def calculate_gpa(subjects):
    total_points = 0.0
    total_hours = 0.0
    for sub in subjects:
        if sub['grade'] in GRADING_SCALE:
            points = GRADING_SCALE[sub['grade']]
            total_points += points * sub['hours']
            total_hours += sub['hours']
    if total_hours == 0: return 0.0
    return total_points / total_hours

def grades_keyboard(subject_index):
    markup = types.InlineKeyboardMarkup(row_width=4)
    buttons = []
    for grade in GRADING_SCALE.keys():
        callback_data = f"set_{subject_index}_{grade}"
        buttons.append(types.InlineKeyboardButton(grade, callback_data=callback_data))
    markup.add(*buttons)
    markup.add(types.InlineKeyboardButton("❌ حذف المادة", callback_data=f"del_{subject_index}"))
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً يا دكتور 🩺\nالبوت شغال 24 ساعة (On Cloud) ☁️")

@bot.message_handler(func=lambda message: message.text == "🧮 احسب GPA")
def show_gpa_interface(message):
    # (نفس الكود السابق، للتسهيل هنا اختصار)
    bot.reply_to(message, "اضغط /start عشان نبدأ من جديد")

# ... (باقي دوال البوت زي ما هي في الكود اللي فات بالظبط) ...
# ... (Add Subject, Callbacks, etc.) ...

# --- تشغيل البوت مع السيرفر الوهمي ---
if __name__ == "__main__":
    keep_alive()  # تشغيل السيرفر الوهمي في الخلفية
    bot.infinity_polling()
