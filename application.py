import telebot
import os
from telegram_app.keyboard.keyboard_app import KeyBoardApp
from telegram_app.text_messages.text_message_app import TextMessageApp
from telegram_app.db_controller.user_controller import UserController

token = os.getenv("TOKEN")
bot = telebot.TeleBot(token)


@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    keyboard = KeyBoardApp()
    text_message = TextMessageApp()
    user_controller = UserController(message=message)

    user_controller.add_new_user()
    user_controller.change_user_state()
    user_controller.change_user_role()
    user_controller.set_user_in_db()
    user_controller.add_new_team()

    bot.send_message(
        user_controller.user.id,
        text_message.get_text_message_for_yourself(user=user_controller.user, new_user=user_controller.user_list[0]),
        reply_markup=keyboard.get_keyboard(user=user_controller.user, teams=user_controller.team_list)
    )

    user_controller.get_user_list_by_same_role()
    for user in user_controller.user_list:
        bot.send_message(user.id, text_message.get_text_message_for_your_group(user_controller.user, message))


bot.polling(none_stop=True, interval=0)
