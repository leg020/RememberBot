import sqlite3

connection = sqlite3.connect("remember_bot.db")
cur = connection.cursor()
cur.execute("CREATE TABLE employees(id, name, role)")
res = cur.execute("SELECT name FROM sqlite_master")
res.fetchone()
