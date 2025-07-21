import telebot
import os
from db.database import DataBase
from db.tables import DB_NAME, Employees
from models.user_model import UserModel
from telegram_app.application import Application

token = os.getenv("TOKEN")
bot = telebot.TeleBot(token)


@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    db = DataBase(DB_NAME)
    user_model = UserModel()
    telegram_app = Application()
    message_answer = None
    message_keyboard = None
    employee = db.select_from_table(Employees(), id=message.from_user.id)
    if not employee:
        if not message.from_user.is_bot:
            db.insert_in_table(user_model.add_new_user(message))
            print(f'add_new_user {message.from_user.first_name}')
            message_answer = telegram_app.get_text_message()
            bot.send_message(message.from_user.id, message_answer)

    else:

        updated_user = user_model.update_user(user=employee[0], message=message)
        message_keyboard = telegram_app.get_keyboard(user=updated_user, message=message)
        message_answer = telegram_app.get_text_message(user=updated_user, message=message)
        print(updated_user)

        db.update_in_table_by_class(updated_user, id=message.from_user.id)


        employee = db.select_from_table(Employees(), role=updated_user.role)

        a = employee

        bot.send_message(message.from_user.id, message_answer, reply_markup=message_keyboard)




bot.polling(none_stop=True, interval=0)