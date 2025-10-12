from db.tables import Employees, DB_NAME, Team
from constants.roles import Roles
from constants.states import States
from constants.button_text import ButtonText
from db.database import DataBase
from constants.message_text import MessageText
import uuid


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
        self.team_list = []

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
                    team_id=self.db.select_from_table(Team(), code='ADMIN')[0].id
                )
            )
            self.user = self.db.select_from_table(Employees(), id=self.message.from_user.id)[0]

    def change_user_state(self):

        if self.message.text == self.button_text.CREATE_PR_BUTTON:
            self.user.state = self.states.ADD_PR

        if self.message.text == self.button_text.RETURN and self.user.state == self.states.ADD_PR:
            self.user.state = self.states.MAIN

        if self.user.role == self.roles.ADMIN:
            if self.message.text == self.button_text.ADD_NEW_TEAM:



                new_teams_list = self.db.select_from_table(Team(), is_edit=1)
                new_team = new_teams_list[0] if len(new_teams_list) > 0 else None
                if new_team is None:
                    self.db.insert_in_table(
                        Team(
                            id=str(uuid.uuid4()),
                            code='NEW',
                            name='NEW',
                            is_edit=1
                        )
                    )

                self.user.state = self.states.ADD_TEAM_NAME

            elif self.message.text == self.button_text.ADD_NEW_USER:
                self.user_list = self.db.select_from_table(Employees(), role=self.roles.NEW)
                if self.user_list:
                    self.user.state = self.states.ADD_NEW_USER_TEAM
                    self.team_list = self.db.select_from_table(Team())

            elif self.user.state in (
                    self.states.ADD_TEAM_NAME,
                    self.states.ADD_TEAM_CODE,
                    self.states.SAVE_TEAM_NAME,
                    self.states.SAVE_TEAM_CODE,
                    self.states.NEW_USER_SAVED
                    ) and self.message.text in (self.button_text.RETURN, self.button_text.COMPLETE_CREATING_TEAM):

                if self.message.text == self.button_text.RETURN:
                    self.db.delete_from_table(Team(), is_edit=1)

                self.user.state = self.states.MAIN

            elif self.user.state == self.states.ADD_TEAM_NAME and self.message.text is not None:

                new_teams_list = self.db.select_from_table(Team(), is_edit=1)
                new_team = new_teams_list[0] if len(new_teams_list) > 0 else None
                if new_team is not None:
                    new_team.name = self.message.text
                    self.db.update_in_table_by_class(new_team, id=str(new_team.id))

                    self.user.state = self.states.SAVE_TEAM_NAME

            elif self.user.state == self.states.SAVE_TEAM_NAME:
                self.user.state = self.states.ADD_TEAM_CODE

            elif self.user.state == self.states.ADD_TEAM_CODE and self.message.text is not None:

                new_teams_list = self.db.select_from_table(Team(), is_edit=1)
                new_team = new_teams_list[0] if len(new_teams_list) > 0 else None
                if new_team is not None:
                    new_team.code = self.message.text
                    new_team.is_edit = 0
                    self.db.update_in_table_by_class(new_team, id=str(new_team.id))

                    self.user.state = self.states.SAVE_TEAM_CODE

            elif self.user.state == self.states.ADD_NEW_USER_TEAM:
                team_for_new_user = self.db.select_from_table(Team(), code=self.message.text)
                self.user_list = self.db.select_from_table(Employees(), role=self.roles.NEW)
                if team_for_new_user and self.user_list:
                    self.user_list[0].team_id = team_for_new_user[0].id
                    self.db.update_in_table_by_class(self.user_list[0], id=self.user_list[0].id)
                    self.user.state = self.states.ADD_NEW_USER_ROLE

            elif self.user.state == self.states.ADD_NEW_USER_ROLE:
                self.user_list = self.db.select_from_table(Employees(), role=self.roles.NEW)
                if self.user_list and self.message.text in list(self.roles.__dict__.values()):
                    self.user_list[0].role = self.message.text
                    self.db.update_in_table_by_class(self.user_list[0], id=self.user_list[0].id)
                    self.user.state = self.states.NEW_USER_SAVED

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
