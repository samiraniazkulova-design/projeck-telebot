#from time import sleep

#TOKEN = "8694733879:AAEWJYgsJghhIOe64zpUY7jJiM548Jn4mss"

#bot = telebot.TeleBot(TOKEN)

#@bot.message_handler(commands=['start'])
#def start(message):
  #  bot.send_message(message.chat.id,'Привет чем я могу помочь')

#@bot.message_handler(content_types=['text'])
#def text(message):
    ##if message.text == 'эмне жанылык':
    #   bot.send_message(message.chat.id, 'пока нечего')
    #elif message.text == "что ты умеешь":
    ### else:
    #    bot.send_message(message.chat.id, 'я тебя не понимаю')


#bot.infinity_polling() # запуск бота

import telebot

# Өзүңдүн токениңди ушул жерге жаз
TOKEN = '8944208603:AAEervaqi2ktpvVhy4DXAoficyuXG8hXGx8'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = (
        "Доступные команды и функции:\n"
        "/help — описание всех доступных функций\n"
        "/about — информация о боте\n"
        "Напиши 'Сайт' — чтобы получить ссылку на интересный ресурс\n"
        "Напиши 'Фото' — чтобы получить случайное изображение"
    )
    bot.reply_to(message, help_text)

@bot.message_handler(commands=['about'])
def send_about(message):
    bot.reply_to(message, "Это учебный бот, созданный для освоения базовых функций Telegram API.")

# Тексттик билдирүүлөрдү иштетүү (Сайт жана Фото)
@bot.message_handler(content_types=['text'])
def handle_text(message):
    # Текстти кичинекей тамгага айлантып, ашыкча боштуктарды өчүрөбүз
    user_text = message.text.strip().lower()
    
    if "сайт" in user_text:
        # СУНУШ: Бул жерге каалаган сайтыңдын шилтемесин койсоң болот
        my_website = "https://www.python.org"  # Азыр Pythonдун расмий сайты турат
        bot.send_message(message.chat.id, f"Бул жерде кызыктуу сайт: {my_website}")
        
    elif "фото" in user_text:
        # БРАУЗЕРДЕН СҮРӨТ ЖҮКТӨӨ:
        # Браузерден каалаган сүрөттү таап, үстүнclick кылып "Копировать URL картинки" (же "Copy image address") басып, төмөнкү жерге чапта (папкадагы эмес, интернеттеги шилтеме болуш керек):
        my_photo_url = "https://images.unsplash.com/photo-1549880338-65ddcdfd017b?q=80&w=1000" 
        
        bot.send_photo(message.chat.id, my_photo_url, caption="Браузерден жүктөлгөн сүрөт!")
        
    else:
        bot.send_message(message.chat.id, "Мен сени түшүнбөдүм. 'Сайт' же 'Фото' деп жазып көр.")

if __name__ == '__main__':
    print("Бот ийгиликтүү иштеп жатат...")
    bot.infinity_polling()