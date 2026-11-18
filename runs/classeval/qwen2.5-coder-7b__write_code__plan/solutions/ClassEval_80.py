class SQLQueryBuilder:
    @staticmethod
    def select(table, columns='*', where=None):
        query = f'SELECT {columns} FROM {table}'
        if where:
            query += ' WHERE ' + ' AND '.join([f'{key}={value}' if isinstance(value, (int, float)) else f'{key}={value!r}' for key, value in where.items()])
        return query

    @staticmethod
    def insert(table, data):
        columns = ', '.join(data.keys())
        values = ', '.join([value if isinstance(value, (int, float)) else f'{value!r}' for value in data.values()])
        return f'INSERT INTO {table} ({columns}) VALUES ({values})'

    @staticmethod
    def delete(table, where=None):
        query = f'DELETE FROM {table}'
        if where:
            query += ' WHERE ' + ' AND '.join([f'{key}={value}' if isinstance(value, (int, float)) else f'{key}={value!r}' for key, value in where.items()])
        return query

    @staticmethod
    def update(table, data, where=None):
        set_clause = ', '.join([f'{key}={value}' if isinstance(value, (int, float)) else f'{key}={value!r}' for key, value in data.items()])
        query = f'UPDATE {table} SET {set_clause}'
        if where:
            query += ' WHERE ' + ' AND '.join([f'{key}={value}' if isinstance(value, (int, float)) else f'{key}={value!r}' for key, value in where.items()])
        return query