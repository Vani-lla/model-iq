class ClassRegistrationSystem:
    def __init__(self):
        self.students = []
        self.students_registration_classes = {}

    def register_student(self, student):
        self.students.append(student)
        if student['name'] in self.students_registration_classes:
            self.students_registration_classes[student['name']].append(student['major'])
        else:
            self.students_registration_classes[student['name']] = [student['major']]
        return 1

    def register_class(self, student_name, class_name):
        if student_name in self.students_registration_classes:
            self.students_registration_classes[student_name].append(class_name)
        else:
            self.students_registration_classes[student_name] = [class_name]
        return self.students_registration_classes[student_name]

    def get_students_by_major(self, major):
        return [student['name'] for student in self.students if student['major'] == major]

    def get_all_major(self):
        return list(set([student['major'] for student in self.students]))

    def get_most_popular_class_in_major(self, major):
        classes = [self.students_registration_classes[student]['classes'] for student in self.students if student['major'] == major]
        return max(classes, key=lambda x: len(x))
