class AssessmentSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, name, grade, major):
        self.students[name] = {'name': name, 'grade': grade, 'major': major, 'courses': {}}

    def add_course_score(self, name, course, score):
        if name in self.students:
            self.students[name]['courses'][course] = score

    def get_gpa(self, name):
        if name in self.students and self.students[name]['courses']:
            total_score = sum(self.students[name]['courses'].values())
            total_courses = len(self.students[name]['courses'])
            return total_score / total_courses
        return None

    def get_all_students_with_fail_course(self):
        fail_students = []
        for student in self.students.values():
            if any(score < 60 for score in student['courses'].values()):
                fail_students.append(student['name'])
        return fail_students

    def get_course_average(self, course):
        total_score = 0
        count = 0
        for student in self.students.values():
            if course in student['courses']:
                total_score += student['courses'][course]
                count += 1
        if count == 0:
            return None
        return total_score / count

    def get_top_student(self):
        top_student = None
        highest_gpa = -1
        for student in self.students.values():
            gpa = self.get_gpa(student['name'])
            if gpa is not None and gpa > highest_gpa:
                highest_gpa = gpa
                top_student = student['name']
        return top_student