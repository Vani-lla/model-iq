from datetime import datetime

class Classroom:
    def __init__(self, id):
        self.id = id
        self.courses = []

    def add_course(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def remove_course(self, course):
        if course in self.courses:
            self.courses.remove(course)

    def is_free_at(self, check_time):
        check_time = datetime.strptime(check_time, '%H:%M').time()
        for course in self.courses:
            course_start = datetime.strptime(course['start_time'], '%H:%M').time()
            course_end = datetime.strptime(course['end_time'], '%H:%M').time()
            if check_time >= course_start and check_time <= course_end:
                return False
        return True

    def check_course_conflict(self, new_course):
        new_course_start = datetime.strptime(new_course['start_time'], '%H:%M').time()
        new_course_end = datetime.strptime(new_course['end_time'], '%H:%M').time()
        for course in self.courses:
            course_start = datetime.strptime(course['start_time'], '%H:%M').time()
            course_end = datetime.strptime(course['end_time'], '%H:%M').time()
            if new_course_start >= course_start and new_course_start <= course_end or new_course_end >= course_start and new_course_end <= course_end:
                return False
        return True