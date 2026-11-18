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
        for row in data:
            placeholders = ', '.join(['?'] * len(row.values()))
            columns = ', '.join(row.keys())
            self.cursor.execute(f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})', list(row.values()))
        self.connection.commit()

    def search_database(self, table_name, name):
        self.cursor.execute(f'SELECT * FROM {table_name} WHERE {name} = ?', (name,))
        return self.cursor.fetchall()

    def delete_from_database(self, table_name, name):
        self.cursor.execute(f'DELETE FROM {table_name} WHERE {name} = ?', (name,))
        self.connection.commit()

    def close(self):
        self.connection.close()