import telebot
from constants.button_text import ButtonText


class KeyBoardButtons:

    def __init__(self):
        self.button_text = ButtonText()
        self.keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)

        self.create_pr_button = telebot.types.KeyboardButton(text=self.button_text.CREATE_PR_BUTTON)
        self.return_button = telebot.types.KeyboardButton(text=self.button_text.RETURN)
        self.add_new_team = telebot.types.KeyboardButton(text=self.button_text.ADD_NEW_TEAM)
        self.next_button = telebot.types.KeyboardButton(text=self.button_text.NEXT)
        self.complete_button = telebot.types.KeyboardButton(text=self.button_text.COMPLETE_CREATING_TEAM)
        self.add_new_user = telebot.types.KeyboardButton(text=self.button_text.ADD_NEW_USER)

    def get_main_keyboard(self):
        return self.keyboard.add(self.create_pr_button)

    def get_return_keyboard(self):
        return self.keyboard.add(self.return_button)

    def get_main_admin_keyboard(self):
        return self.keyboard.add(self.add_new_team, self.create_pr_button, self.add_new_user)

    def get_edit_team_keyboard(self):
        return self.keyboard.add(self.next_button, self.return_button)

    def get_complete_team_keyboard(self):
        return self.keyboard.add(self.complete_button)

    def get_keyboard_by_list(self, button_list):
        for button in button_list:
            self.keyboard.add(telebot.types.KeyboardButton(text=button))
        return self.keyboard
