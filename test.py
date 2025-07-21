import sqlite3
from db.tables import Employees, DB_NAME
from db.database import DataBase
from db.scripts import insert_into_table_by_class, select_from_table_by_class, update_in_table_by_class



def insert_into():
    connection = sqlite3.connect("remember_bot.db")
    cur = connection.cursor()
    res = cur.execute("""
        INSERT INTO employees VALUES
            ('12', 'Sasha', 'ADMIN')
        """)
    connection.commit()


def select():
    connection = sqlite3.connect("remember_bot.db")
    cur = connection.cursor()
    res = cur.execute("SELECT * FROM employees")
    print(res.fetchall())


def create_table():
    c = DataBase(DB_NAME)
    c.create_table(Employees())

def insert_data():
    c = DataBase(DB_NAME)
    a = Employees(id=12, role='role12', name='name12')
    c.insert_in_table(a)
    a = Employees(id=13, name='name14', role='role13',)
    c.insert_in_table(a)

def get_data():
    c = DataBase(DB_NAME)
    a = Employees()
    l = c.select_from_table(a)
    pass


create_table()
#get_data()

#print(select_from_table_by_class(dataclass=Employees()))
#a = Employees()
#c = {'id': 4, 'role': "ADMIN"}
#print(update_in_table_by_class(dataclass=a, kwargs=c))