from dataclasses import dataclass

DB_NAME = "remember_bot.db"


@dataclass
class Employees:
    id: int = 'INTEGER PRIMARY KEY'
    first_name: str = 'TEXT'
    username: str = 'TEXT'
    last_name: str = 'TEXT'
    role: str = 'TEXT'
    state: str = 'TEXT'
    team_id: str = 'TEXT'


@dataclass
class Team:
    id: str = 'TEXT PRIMARY KEY'
    code: str = 'TEXT'
    name: str = 'TEXT'
    is_edit: int = 'INTEGER'
