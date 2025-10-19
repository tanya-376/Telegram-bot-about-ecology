import telebot
import random
import new_s
import os
bot = telebot.TeleBot("TOKEN")

@bot.message_handler(commands=["start"])
def send_start(message):
    bot.reply_to(message, "Здравствуй. Я эко-бот.")

@bot.message_handler(commands=["state"])
def send_news(message):
    bot.send_message(message.chat.id,new_s.sendi())


@bot.message_handler(commands=["quiz"])
def create_poll(message):
    bot.send_message(message.chat.id, "Тест на знание экологии")
    answer_options = ["Конечно да", "мне так удобнее", "Это неправильно",]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Пока ты чистишь зубы у тебя льётся вода...Это правильно или нет ",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )

    answer_options = ["Пластика", "Обычных магазинов", "Tкани", "Xодить надо только с рюкзаками"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="За покупками надо ходить с пакетами из...",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )




@bot.message_handler(commands=['mem'])
def send_my_photo(message):
    meem = os.listdir('ecomem')
    with open(f'ecomem/{random.choice(meem)}', 'rb') as f:
        bot.send_photo(message.chat.id, f)



bot.polling()
