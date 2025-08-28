from constants.roles import Roles
from constants.states import States
from constants.message_text import MessageText
from db.tables import Employees


class TextMessageApp:

    def __init__(self):
        self.state = States()
        self.role = Roles()
        self.message_text_answer = MessageText()

    def get_text_message_for_yourself(self, user: Employees = None):

        if user is None:
            return self.message_text_answer.HELLO_FOR_NEW_USER

        if user.role == self.role.NEW and user.state == self.state.MAIN:
                return self.message_text_answer.WAITING_FOR_ADMIN
        else:
            if user.state == self.state.MAIN:
                return self.message_text_answer.MAIN_MENU

            if user.state == self.state.ADD_PR:
                return self.message_text_answer.ADD_PR_MESSAGE

            if user.state == self.state.ADD_TEAM_NAME:
                return self.message_text_answer.ADD_TEAM_NAME

            if user.state == self.state.SAVE_TEAM_NAME:
                return self.message_text_answer.SAVE_TEAM_NAME

            if user.state == self.state.ADD_TEAM_CODE:
                return self.message_text_answer.ADD_TEAM_CODE

            if user.state == self.state.SAVE_TEAM_CODE:
                return self.message_text_answer.CREATED_TEAM

    def get_text_message_for_your_group(self, user: Employees, message):
        if user.state == self.state.ADD_PR:
            return self.message_text_answer.NEED_TO_REVIEW + message.text
        else:
            return self.message_text_answer.MISTAKE_MESSAGE
