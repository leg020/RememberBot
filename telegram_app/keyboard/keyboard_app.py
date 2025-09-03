from telegram_app.keyboard.keyboards import KeyBoardButtons
from constants.roles import Roles
from constants.states import States
from db.tables import Employees


class KeyBoardApp:

    def __init__(self):
        self.key_buttons = KeyBoardButtons()
        self.state = States()
        self.role = Roles()

    def get_keyboard(self, user: Employees, teams):
        if user.role != self.role.NEW:
            if user.state == self.state.ADD_PR or \
                    user.state == self.state.ADD_TEAM_CODE or \
                    user.state == self.state.ADD_TEAM_NAME:
                return self.key_buttons.get_return_keyboard()

            if user.state == self.state.SAVE_TEAM_NAME:
                return self.key_buttons.get_edit_team_keyboard()

            if user.state == self.state.SAVE_TEAM_CODE:
                return self.key_buttons.get_complete_team_keyboard()

            if user.state == self.state.NEW_USER_SAVED:
                return self.key_buttons.get_complete_team_keyboard()

            if user.state == self.state.MAIN and user.role != self.role.ADMIN:
                return self.key_buttons.get_main_keyboard()

            if user.state == self.state.MAIN and user.role == self.role.ADMIN:
                return self.key_buttons.get_main_admin_keyboard()

            if user.state == self.state.ADD_NEW_USER_TEAM and user.role == self.role.ADMIN:
                return self.key_buttons.get_keyboard_by_list([team.code for team in teams])

            if user.state == self.state.ADD_NEW_USER_ROLE and user.role == self.role.ADMIN:
                return self.key_buttons.get_keyboard_by_list(list(self.role.__dict__.values()))
