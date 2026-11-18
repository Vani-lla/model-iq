import sqlite3
import pandas as pd

class DatabaseProcessor:
    def __init__(self, database_name):
        self.database_name = database_name

    def create_table(self, table_name, key1, key2):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute(f'CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY, {key1} TEXT, {key2} INTEGER)')
        conn.commit()
        conn.close()

    def insert_into_database(self, table_name, data):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        placeholders = ', '.join(['?' for _ in range(len(data[0]))])
        columns = ', '.join(data[0].keys())
        query = f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})'
        c.executemany(query, data)
        conn.commit()
        conn.close()

    def search_database(self, table_name, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        query = f'SELECT * FROM {table_name} WHERE {list(data[0].keys())[0]} = ?'
        c.execute(query, (name,))
        result = c.fetchall()
        conn.close()
        return result

    def delete_from_database(self, table_name, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        query = f'DELETE FROM {table_name} WHERE {list(data[0].keys())[0]} = ?'
        c.execute(query, (name,))
        conn.commit()
        conn.close()