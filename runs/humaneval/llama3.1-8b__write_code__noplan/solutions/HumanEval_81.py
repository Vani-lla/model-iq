def numerical_letter_grade(grades):
    letter_grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-', 'E']
    return [letter_grades[i] for i in range(len(letter_grades)) if i < min(grades)]

print(numerical_letter_grade([4.0, 3, 1.7, 2, 3.5]))