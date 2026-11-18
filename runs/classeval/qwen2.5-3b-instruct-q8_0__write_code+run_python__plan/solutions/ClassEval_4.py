class AssessmentSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, name, grade, major):
        self.students[name] = {'name': name, 'grade': grade, 'major': major, 'courses': {}}

    def add_course_score(self, name, course, score):
        if name in self.students:
            if course in self.students[name]['courses']:
                self.students[name]['courses'][course] += score
            else:
                self.students[name]['courses'][course] = score

    def get_gpa(self, name):
        if name in self.students:
            total_score = sum(self.students[name]['courses'].values())
            total_courses = len(self.students[name]['courses'])
            if total_courses > 0:
                return total_score / total_courses
            else:
                return None
        else:
            return None

    def get_all_students_with_fail_course(self):
        fail_students = []
        for student in self.students.values():
            for course, score in student['courses'].items():
                if score < 60:
                    fail_students.append(student['name'])
                    break
        return fail_students

    def get_course_average(self, course):
        total_score = 0
        total_students = 0
        for student in self.students.values():
            if course in student['courses']:
                total_score += student['courses'][course]
                total_students += 1
        if total_students > 0:
            return total_score / total_students
        else:
            return None

    def get_top_student(self):
        top_student = None
        highest_gpa = -1
        for student in self.students.values():
            gpa = self.get_gpa(student['name'])
            if gpa is not None and gpa > highest_gpa:
                highest_gpa = gpa
                top_student = student['name']
        return top_student