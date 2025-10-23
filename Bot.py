import telebot
from telebot import types

TOKEN = "8282026704:AAFXKJ7dkHzYn6r1T5EPnFzO-gELTYCFgfQ"
ADMINS = [5628812533]  # ضع هنا رقم ID الخاص بك

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🔍 كشف حالة الصيانة", "⚠️ الإبلاغ عن مشكلة")
    bot.send_message(message.chat.id, "👋 مرحبًا بك في بوت محل الصيانة!\nاختر من القائمة أدناه:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🔍 كشف حالة الصيانة")
def check_status(message):
    bot.send_message(message.chat.id, "📱 أرسل رقم IMEI متبوعًا برقم هاتفك مثل:\n\n123456789012345 0599000000")

@bot.message_handler(func=lambda m: m.text == "⚠️ الإبلاغ عن مشكلة")
def report_problem(message):
    bot.send_message(message.chat.id, "✍️ من فضلك أرسل وصف المشكلة التي تواجهها:")

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    if message.chat.id not in ADMINS:
        for admin in ADMINS:
            bot.send_message(admin, f"📩 بلاغ جديد من @{message.from_user.username or 'بدون اسم مستخدم'}:\n\n{message.text}")
        bot.send_message(message.chat.id, "✅ تم إرسال بلاغك إلى مركز الصيانة. سيتم التواصل معك قريبًا.")

print("🤖 البوت يعمل الآن ...")
bot.infinity_polling()
