import sqlite3

class StudentDatabaseProcessor:
    def __init__(self, database_name):
        self.database_name = database_name
        self.connection = sqlite3.connect(self.database_name)
        self.cursor = self.connection.cursor()

    def create_student_table(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS students
                             (ID INTEGER PRIMARY KEY AUTOINCREMENT,
                              name TEXT NOT NULL,
                              age INTEGER NOT NULL,
                              gender TEXT NOT NULL,
                              grade INTEGER NOT NULL)''')
        self.connection.commit()

    def insert_student(self, student_data):
        self.cursor.execute('''INSERT INTO students (name, age, gender, grade)
                             VALUES (?, ?, ?, ?)''', (student_data['name'], student_data['age'], student_data['gender'], student_data['grade']))
        self.connection.commit()

    def search_student_by_name(self, name):
        self.cursor.execute('''SELECT * FROM students WHERE name = ?''', (name,))
        return self.cursor.fetchall()

    def delete_student_by_name(self, name):
        self.cursor.execute('''DELETE FROM students WHERE name = ?''', (name,))
        self.connection.commit()

    def __del__(self):
        self.connection.close()