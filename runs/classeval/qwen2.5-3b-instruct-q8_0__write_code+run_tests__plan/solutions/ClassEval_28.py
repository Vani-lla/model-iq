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
        placeholders = ', '.join(['(' + ', '.join(['?'] * len(data[0])) + ')' for _ in range(len(data))])
        columns = ', '.join(data[0].keys())
        c.execute(f'INSERT INTO {table_name} ({columns}) VALUES {placeholders}', [tuple(row.values()) for row in data])
        conn.commit()
        conn.close()

    def search_database(self, table_name, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute(f'SELECT * FROM {table_name} WHERE {list(data[0].keys())[0]} = ?', (name,))
        result = c.fetchall()
        conn.close()
        return result

    def delete_from_database(self, table_name, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute(f'DELETE FROM {table_name} WHERE {list(data[0].keys())[0]} = ?', (name,))
        conn.commit()
        conn.close()