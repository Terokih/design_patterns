class Singleton:
	_instances = {}

	def __new__(cls, *args, **kargs):
		if cls not in cls._instances:
			cls._instances[cls] = super().__new__(cls)

		return cls._instances[cls]


obj1 = Singleton()
obj2 = Singleton()

print(obj1 is obj2)

import sqlite3


class DataBaseConnetion(Singleton):
	connection = None

	def __init__(self):
		if self.connection is None:
			self.connection = sqlite3.connect("database.db")

	def query(self, query):
		cursor = self.connection.cursor()
		cursor.execute(query)
		self.connection.commit()

	def close(self):
		self.connection.close()


db1 = DataBaseConnetion()

db1.query("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")

db2 = DataBaseConnetion()
db2.query("INSERT INTO users (name) VALUES ('Tom')")

print(db1 is db2)
