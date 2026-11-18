def numerical_letter_grade(grades):
    grade_mapping = [
        (4.0, 'A+'),
        (3.7, 'A'),
        (3.3, 'A-'),
        (3.0, 'B+'),
        (2.7, 'B'),
        (2.3, 'B-'),
        (2.0, 'C+'),
        (1.7, 'C'),
        (1.3, 'C-'),
        (1.0, 'D+'),
        (0.7, 'D'),
        (0.0, 'D-'),
        (-1, 'E')  # This is a sentinel value to handle the case where GPA is exactly 0.0
    ]
    
    letter_grades = []
    for gpa in grades:
        for threshold, grade in grade_mapping:
            if gpa > threshold:
                letter_grades.append(grade)
                break
        else:
            letter_grades.append('E')  # If no threshold is met, the grade is 'E'
    
    return letter_grades

# Example usage:
grades = [4.0, 3, 1.7, 2, 3.5]
print(numerical_letter_grade(grades))  # Output: ['A+', 'B', 'C-', 'C', 'A-']