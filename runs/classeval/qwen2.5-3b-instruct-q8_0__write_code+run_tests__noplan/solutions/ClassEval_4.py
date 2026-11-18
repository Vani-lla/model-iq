system = AssessmentSystem()

system.add_student('student 1', 3, 'SE')

system.add_course_score('student 1', 'math', 94)

system.add_course_score('student 1', 'Computer Network', 92)

system.add_course_score('student 2', 'math', 59)

system.add_course_score('student 2', 'Computer Network', 97)

system.get_gpa('student 1')

system.get_all_students_with_fail_course()

system.get_course_average('math')

system.get_course_average('Computer Network')

system.get_top_student()