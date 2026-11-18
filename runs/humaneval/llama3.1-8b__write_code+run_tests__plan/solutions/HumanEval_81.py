def numerical_letter_grade(grades):
    # Define the GPA thresholds
    thresholds = [(4.0, 'A+'), (3.7, 'A'), (3.3, 'A-'), (3.0, 'B+'), (2.7, 'B'), (2.3, 'B-'), (2.0, 'C+'), (1.7, 'C'), (1.3, 'C-'), (1.0, 'D+'), (0.7, 'D'), (0.0, 'D-')]

    # Create a list to store the letter grades
    letter_grades = []

    # Iterate through the GPAs and assign the corresponding letter grades
    for gpa in grades:
        for threshold in thresholds:
            if gpa >= threshold[0]:
                letter_grades.append(threshold[1])
                break

    return letter_grades