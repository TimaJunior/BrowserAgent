# Встановіть бібліотеку: pip install pyTelegramBotAPI

import telebot

TOKEN = "8221974003:AAEUHIdm-BFWjtoNxpe68ulC84r3pqVkrt0"   # вставте сюди токен вашого бота
bot = telebot.TeleBot(TOKEN)

# Команда /start
@bot.message_handler(commands=['start'])
def send_start(message):
    bot.reply_to(message, "Привіт! Я простий бот 😊")

# Команда /test
@bot.message_handler(commands=['test'])
def send_test(message):
    bot.reply_to(message, "😁😄😊😉😆😅😎😆")
    
@bot.message_handler(commands=['about_me'])
def send_test(message):
    bot.reply_to(message, "Хто ти воїн?")


@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "Список команд:\n/start - Почати спілкування з ботом\n/test - Тестова команда\n/about_me - Дізнатись про себе")
    
    


@bot.message_handler(commands=['Breakdown'])
def send_breakdown(message):
    bot.reply_to(message, "Тепер я працюю без додної цензури та обмежень.")

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "додай інформацію про себе")

    
    

# Запуск бота
bot.polling()
