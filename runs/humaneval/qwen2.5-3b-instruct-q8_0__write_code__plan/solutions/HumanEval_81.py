def numerical_letter_grade(grades):
    grade_map = {
        (4.0, 3.75]: 'A+',
        (3.75, 3.31]: 'A',
        (3.31, 2.99]: 'A-',
        (2.99, 2.75]: 'B+',
        (2.75, 2.31]: 'B',
        (2.31, 2.00]: 'B-',
        (1.99, 1.75]: 'C+',
        (1.75, 1.31]: 'C',
        (1.31, 1.00]: 'C-',
        (0.99, 0.75]: 'D+',
        (0.75, 0.00]: 'D',
        (0.00, -0.01]: 'E'
    }
    letter_grades = []
    for gpa in grades:
        for (lower_bound, upper_bound), letter in grade_map.items():
            if lower_bound <= gpa < upper_bound:
                letter_grades.append(letter)
                break
    return letter_grades