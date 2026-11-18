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
            if check_time >= course['start_time'] and check_time <= course['end_time']:
                return False
        return True

    def check_course_conflict(self, new_course):
        new_course_time = datetime.strptime(new_course['start_time'], '%H:%M').time()
        for course in self.courses:
            if new_course_time >= course['start_time'] and new_course_time <= course['end_time'] or new_course_time == course['end_time']:
                return False
        return True