from telegram_app.keyboard import KeyBoardButtons
from db.tables import Employees
from constants.roles import Roles
from constants.states import States
from constants.message_text import MessageText
from constants.button_text import ButtonText


class Application:

    def __init__(self):
        self.key_buttons = KeyBoardButtons()
        self.message_text_answer = MessageText()
        self.button_text = ButtonText()
        self.state = States()
        self.role = Roles()

    def get_keyboard(self, user: Employees, message):
        if user.role != self.role.NEW:
            if user.state == self.state.ADD_PR:
                return self.key_buttons.get_return_keyboard()

            if user.state == self.state.MAIN:
                return self.key_buttons.get_main_keyboard()

    def get_text_message(self, user: Employees = None, message=None):
        if user is None:
            return self.message_text_answer.HELLO_FOR_NEW_USER

        if user.role == self.role.NEW:
            if user.state == self.state.MAIN:
                return self.message_text_answer.WAITING_FOR_ADMIN
        else:
            if user.state == self.state.MAIN:
                return self.message_text_answer.MAIN_MENU

            if user.state == self.state.ADD_PR:
                return self.message_text_answer.ADD_PR_MESSAGE
