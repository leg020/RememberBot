from db.tables import Employees
from constants.roles import Roles
from constants.states import States
from constants.message_text import MessageText
from constants.button_text import ButtonText


class UserModel:

    def __init__(self):
        self.message_text_answer = MessageText()
        self.button_text = ButtonText()
        self.states = States
        self.roles = Roles()

    def add_new_user(self, message):
        return Employees(
            id=message.from_user.id,
            first_name=message.from_user.first_name,
            username=message.from_user.username,
            last_name=message.from_user.last_name,
            state=self.states.MAIN,
            role=self.roles.NEW
        )

    def update_user(self, user: Employees, message):
        if message.text == self.message_text_answer.BECAME_ADMIN:
            user.role = self.roles.ADMIN

        if message.text == self.button_text.CREATE_PR_BUTTON:
            user.state = self.states.ADD_PR

        if message.text == self.button_text.RETURN and user.state == self.states.ADD_PR:
            user.state = self.states.MAIN

        return user

