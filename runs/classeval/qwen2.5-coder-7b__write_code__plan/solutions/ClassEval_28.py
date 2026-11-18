import sqlite3
import pandas as pd

class DatabaseProcessor:
    def __init__(self, database_name):
        self.database_name = database_name
        self.connection = sqlite3.connect(self.database_name)
        self.cursor = self.connection.cursor()

    def create_table(self, table_name, key1, key2):
        self.cursor.execute(f"""
CREATE TABLE IF NOT EXISTS {table_name} (
    id INTEGER PRIMARY KEY,
    {key1} TEXT,
    {key2} INTEGER
)
""")
        self.connection.commit()

    def insert_into_database(self, table_name, data):
        placeholders = ', '.join(['?'] * len(data[0]))
        columns = ', '.join(data[0].keys())
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        self.cursor.executemany(query, [tuple(row.values()) for row in data])
        self.connection.commit()

    def search_database(self, table_name, name):
        query = f"SELECT * FROM {table_name} WHERE {name} = ?"
        self.cursor.execute(query, (name,))
        return self.cursor.fetchall()

    def delete_from_database(self, table_name, name):
        query = f"DELETE FROM {table_name} WHERE {name} = ?"
        self.cursor.execute(query, (name,))
        self.connection.commit()

    def close(self):
        self.connection.close()

    def __del__(self):
        self.close()
