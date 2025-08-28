from db.tables import Employees, DB_NAME, Team
from db.references import team_in_employees
from db.database import DataBase
from db.tables import Team
import uuid


def create_db():
    c = DataBase(DB_NAME)
    c.create_table(Team())
    ref = []
    ref.append(team_in_employees)
    c.create_table(Employees(), ref)
    c.insert_in_table(Team(
        id=str(uuid.uuid4()),
        code='ADMIN',
        name='ADMIN',
        is_edit=0
    ))




create_db()


