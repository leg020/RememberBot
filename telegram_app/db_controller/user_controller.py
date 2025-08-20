from db.tables import Employees, DB_NAME
from constants.roles import Roles
from constants.states import States
from constants.button_text import ButtonText
from db.database import DataBase
from constants.message_text import MessageText


class UserController:

    def __init__(self, message):
        self.button_text = ButtonText()
        self.states = States
        self.roles = Roles()
        self.db = DataBase(DB_NAME)
        self.message_text_answer = MessageText()

        self.message = message
        self.user_list = self.db.select_from_table(Employees(), id=message.from_user.id)
        self.user = self.user_list[0] if len(self.user_list) > 0 else None

    def add_new_user(self):
        if not self.user:
            self.db.insert_in_table(
                Employees(
                    id=self.message.from_user.id,
                    first_name=self.message.from_user.first_name,
                    username=self.message.from_user.username,
                    last_name=self.message.from_user.last_name,
                    state=self.states.MAIN,
                    role=self.roles.NEW,
                    team_id=1
                )
            )
            self.user = self.db.select_from_table(Employees(), id=self.message.from_user.id)[0]

    def change_user_state(self):

        if self.message.text == self.button_text.CREATE_PR_BUTTON:
            self.user.state = self.states.ADD_PR

        if self.message.text == self.button_text.RETURN and self.user.state == self.states.ADD_PR:
            self.user.state = self.states.MAIN

    def change_user_role(self):

        if self.message.text == self.message_text_answer.BECAME_ADMIN:
            self.user.role = self.roles.ADMIN

    def set_user_in_db(self):
        self.db.update_in_table_by_class(self.user, id=self.message.from_user.id)

    def get_user_list_by_same_role(self):

        self.user_list = []

        if self.user.role != self.roles.NEW and \
                self.user.state == self.states.ADD_PR and \
                self.message.text != self.button_text.CREATE_PR_BUTTON:

            self.user_list = self.db.select_from_table(Employees(), role=self.user.role, team_id=self.user.team_id)

            element_index = None
            for index, item in enumerate(self.user_list):
                if item.id == self.user.id:
                    element_index = index
                    break

            if element_index is not None:
                del self.user_list[element_index]
