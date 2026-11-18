class StudentDatabaseProcessor:
    def __init__(self, database_name):
        self.database_name = database_name

    def create_student_table(self):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, gender TEXT, grade INTEGER)')
        conn.commit()
        conn.close()

    def insert_student(self, student_data):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute('INSERT INTO students (name, age, gender, grade) VALUES (?, ?, ?, ?)',
                  (student_data['name'], student_data['age'], student_data['gender'], student_data['grade']))
        conn.commit()
        conn.close()

    def search_student_by_name(self, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute('SELECT * FROM students WHERE name = ?', (name,))
        result = c.fetchall()
        conn.close()
        return result

    def delete_student_by_name(self, name):
        conn = sqlite3.connect(self.database_name)
        c = conn.cursor()
        c.execute('DELETE FROM students WHERE name = ?', (name,))
        conn.commit()
        conn.close()