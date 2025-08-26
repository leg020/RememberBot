from telegram_app.keyboard.keyboards import KeyBoardButtons
from constants.roles import Roles
from constants.states import States
from db.tables import Employees


class KeyBoardApp:

    def __init__(self):
        self.key_buttons = KeyBoardButtons()
        self.state = States()
        self.role = Roles()

    def get_keyboard(self, user: Employees):
        if user.role != self.role.NEW:
            if user.state == self.state.ADD_PR:
                return self.key_buttons.get_return_keyboard()

            if user.state == self.state.MAIN and user.role != self.role.ADMIN:
                return self.key_buttons.get_main_keyboard()

            if user.state == self.state.MAIN and user.role == self.role.ADMIN:
                return self.key_buttons.get_main_admin_keyboard()
