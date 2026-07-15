import telebot

TOKEN = '8944310815:AAFlsadEzoo_6-hUKbTj6PSvNfm4H5fG4Kc'
bot = telebot.TeleBot(TOKEN)

@bot.message_hander(commands=['start'])
def send_welcome(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    button1 = telebot.types.KeyboardButton('фото')
    button2 = telebot.types.KeyboardButton('видео')
    button3 = telebot.types.KeyboardButton('текст')
    button4 = telebot.types.KeyboardButton("музыка")
    keyboard.add(button1, button2, button3, button4)
    bot.send_message(message.chat.id, 'Привет Чем могу помоч?'.format(message.from_user), reply_markup=keyboard)

@bot.message_handler(func=lambda message:text == 'фото')
def photo(message):
    with open ('https://pin.it/2KHM8DSlx','rd') as img:
        bot.send_photo(message.chat.id, img)
        
@bot.message_handler(func=lambda message: message.text == 'видео')
def video(message):
    with open ('https://pin.it/6k378xExc','rd') as video:
        bot.send_video(message.chat.id, video)

@bot.message_handler(func=lambda message:text == 'текст')
def text(message):
    bot.send_message(message.chat.id, 'справачная информация')

@bot.message_handler(func=lambda message: message.text == 'музыка')
def music(message):
    with open('c:\Users\NoutSpace\Downloads\game over.mp3','rd') as music:
        bot.send_audio(message.chat.id, music)


bot.polling()

