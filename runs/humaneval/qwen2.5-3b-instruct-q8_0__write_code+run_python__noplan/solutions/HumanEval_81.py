def numerical_letter_grade(grades):
    grade_table = {
        (4.0, 3.7): 'A+',
        (3.7, 3.3): 'A',
        (3.3, 3.0): 'A-',
        (3.0, 2.7): 'B+',
        (2.7, 2.3): 'B',
        (2.3, 2.0): 'B-',
        (2.0, 1.7): 'C+',
        (1.7, 1.3): 'C',
        (1.3, 1.0): 'C-',
        (1.0, 0.7): 'D+',
        (0.7, 0.0): 'D',
        (0.0, 0.0): 'E',
    }
    letter_grades = []
    for gpa in grades:
        for (lower_bound, upper_bound), grade in grade_table.items():
            if lower_bound <= gpa <= upper_bound:
                letter_grades.append(grade)
                break
    return letter_grades
