import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)

print('bot created...')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        btn1 = telebot.types.KeyboardButton('search')
        btn2 = telebot.types.KeyboardButton('popular')
        btn3 = telebot.types.KeyboardButton('help')
        markup.add(btn1, btn2, btn3)

        bot.send_message(message.chat.id, text='خوش اومدید'
        'لطفا یک گزینه انتخاب کنید', reply_markup=markup)

    except Exception as e:
        bot.send_message(message.chat.id, f'خطا: {e}')



@bot.message_handler(commands=['help'])
def show_help(message):
    try:
        markup = telebot.types.ReplyKeyboardRemove()
        text = ( "راهنمای بات:\n"
                "1. روی Search بزنید تا فیلم جستجو کنید\n"
                "2. روی Popular بزنید تا فیلمهای محبوب را ببینید\n"
                "3. برای شروع مجدد /start بزنید")
        bot.send_message(message.chat.id, text, reply_markup=markup)
    except Exception as e:
            bot.send_message(message.chat.id, f'خطا: {e}')

   

@bot.message_handler(func=lambda  message:True)
def handle_text(message):
    try:
        text = message.text

        if text == 'search':
            msg = bot.send_message(message.chat.id, text='نام فیلم را وارد کن')
            bot.register_next_step_handler(msg, search_movie)

        elif text == 'popular':
            search_movie_popular(message)

        elif text == 'help':
            show_help(message)

        else:
            bot.send_message(message.chat.id, text= 'متوجه نشدم /start را بزنید')
    except Exception as e:
                bot.send_message(message.chat.id, f'خطا: {e}')



def search_movie(message):
    try:
        movie_name = message.text
        results = app_api.get_search_movies(movie_name)

        if not results:
                bot.send_message(message.chat.id, text = 'فیلمی پیدا نشد')
                return
        markup = telebot.types.InlineKeyboardMarkup(row_width=1)
        for movie in results:
                btn_text = f'{movie['title']} ({movie['year']})'
                btn = telebot.types.InlineKeyboardButton(text=btn_text, callback_data=f'movie_{movie['id']}')
                markup.add(btn)
        bot.send_message(message.chat.id, text='یکی از نتایج را انتخاب کن', reply_markup=markup)
    except Exception as e:
                bot.send_message(message.chat.id, f'خطا: {e}')


def search_movie_popular(message):
    try:
        results = app_api.get_search_movies('Incaption')
        if not results:
                bot.send_message(message.chat.id, text = 'خطا در دریافت داده')
                return
        markup = telebot.types.InlineKeyboardMarkup(row_width=1)
        for movie in results:
                btn = telebot.types.InlineKeyboardButton(text=f'{movie['title']} ({movie['year']})', callback_data=f'movie_{movie['id']}') 
                markup.add(btn)    
        bot.send_message(message.chat.id, text='فیلم های محبوب', reply_markup=markup)
    except Exception as e:
                bot.send_message(message.chat.id, f'خطا: {e}')


@bot.callback_query_handler(func=lambda call:call.data.startswith('movie_'))
def show_movie(call):
    try:
        movie_id = call.data.split('_')[1]
        info = app_api.get_movie_info_by_id(movie_id)

        if not info:
                bot.answer_callback_query(call.id, text='خطا در دریافت اطلاعات')
                return

        text = (
        f"عنوان: {info['title']}\n"
        f"سال: {info['year']}\n"
        f"کشور: {info['country']}\n"
        f"کارگردان: {info['director']}\n"
        f"IMDb: {info['imdb']}\n\n")
        bot.answer_callback_query(call.id, text='اطلاعات دریافت شد')
        bot.send_message(call.message.chat.id, text)

    except Exception as e:
                        bot.send_message(call.message.chat.id, f'خطا: {e}')
            
           



if __name__ == '__main__':
       print('Bot is running...')
       bot.infinity_polling()

