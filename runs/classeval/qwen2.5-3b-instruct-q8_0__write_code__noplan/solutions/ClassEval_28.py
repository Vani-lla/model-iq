class DatabaseProcessor:
    def __init__(self, database_name):
        self.connection = sqlite3.connect(database_name)
        self.cursor = self.connection.cursor()

    def create_table(self, table_name, key1, key2):
        self.cursor.execute(f'CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY, {key1} TEXT, {key2} INTEGER)')
        self.connection.commit()

    def insert_into_database(self, table_name, data):
        placeholders = ', '.join(['?' for _ in data[0].keys()])
        columns = ', '.join(data[0].keys())
        self.cursor.executemany(f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})', data)
        self.connection.commit()

    def search_database(self, table_name, name):
        self.cursor.execute(f'SELECT * FROM {table_name} WHERE {list(data[0].keys())[0]} = ?', (name,))
        result = self.cursor.fetchall()
        return result if result else None

    def delete_from_database(self, table_name, name):
        self.cursor.execute(f'DELETE FROM {table_name} WHERE {list(data[0].keys())[0]} = ?', (name,))
        self.connection.commit()