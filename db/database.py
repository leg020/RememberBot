import sqlite3
from copy import deepcopy
from db.scripts import create_table_by_class, \
    insert_into_table_by_class, \
    select_from_table_by_class, \
    update_in_table_by_class, \
    delete_from_table_by_class


class DataBase:

    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_table(self, table_class, references_list=[]):
        self.cursor.execute(create_table_by_class(table_class, references_list))

    def insert_in_table(self, table_class):
        self.cursor.execute(insert_into_table_by_class(table_class))
        self.connection.commit()

    def select_from_table(self, table_class, **kwargs):
        data = []
        data_from_db_list = self.cursor.execute(select_from_table_by_class(table_class, kwargs))
        c = table_class.__dict__
        for item_from_db in data_from_db_list:
            for index, class_item in enumerate(c):
                c[class_item] = item_from_db[index]
            data.append(deepcopy(table_class))
        return data

    def delete_from_table(self, table_class, **kwargs):
        self.cursor.execute(delete_from_table_by_class(table_class, kwargs))
        self.connection.commit()

    def update_in_table_by_class(self, table_class, **kwargs):
        self.cursor.execute(update_in_table_by_class(table_class, kwargs))
        self.connection.commit()

