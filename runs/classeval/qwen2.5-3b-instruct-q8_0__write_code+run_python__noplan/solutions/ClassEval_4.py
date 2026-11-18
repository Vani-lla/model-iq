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
            return total_score / len(self.students[name]['courses'])
        return None

    def get_all_students_with_fail_course(self):
        fail_students = [student for student, info in self.students.items() if any(score < 60 for score in info['courses'].values())]
        return fail_students

    def get_course_average(self, course):
        if any(course in student_courses for student, student_courses in self.students.items()):
            total_score = sum(student_courses[course] for student_courses in self.students.values() if course in student_courses)
            return total_score / len([student_courses[course] for student_courses in self.students.values() if course in student_courses])
        return None

    def get_top_student(self):
        if self.students:
            gpa_scores = {student: self.get_gpa(student) for student in self.students}
            return max(gpa_scores, key=gpa_scores.get)
        return None