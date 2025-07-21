import telebot
from constants.button_text import ButtonText


class KeyBoardButtons:

    def __init__(self):
        self.button_text = ButtonText()

    def get_main_keyboard(self):
        keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
        create_pr_button = telebot.types.KeyboardButton(text=self.button_text.CREATE_PR_BUTTON)
        return keyboard.add(create_pr_button)

    def get_return_keyboard(self):
        keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
        create_pr_button = telebot.types.KeyboardButton(text=self.button_text.RETURN)
        return keyboard.add(create_pr_button)
