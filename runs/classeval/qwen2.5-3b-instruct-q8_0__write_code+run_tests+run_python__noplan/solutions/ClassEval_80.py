class SQLQueryBuilder:
    def __init__(self):
        pass

    @staticmethod
def select(table, columns='*', where=None):
        query = f"SELECT {columns} FROM {table}"
        if where:
            query += f" WHERE {where}"
        return query

    @staticmethod
def insert(table, data):
    keys = ', '.join(data.keys())
    values = ', '.join(['%s'] * len(data))
    query = f"INSERT INTO {table} ({keys}) VALUES ({values})"
    return query

    @staticmethod
def delete(table, where=None):
    query = f"DELETE FROM {table}"
    if where:
        query += f" WHERE {where}"
    return query

    @staticmethod
def update(table, data, where=None):
    set_clause = ', '.join([f'{key}=%s' for key in data.keys()])
    query = f"UPDATE {table} SET {set_clause}"
    if where:
        query += f" WHERE {where}"
    return query