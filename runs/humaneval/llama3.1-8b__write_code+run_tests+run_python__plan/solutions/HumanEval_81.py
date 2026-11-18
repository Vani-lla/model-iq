import numpy as np

def numerical_letter_grade(grades):
    # Define the GPA thresholds
    thresholds = [(4.0, 'A+'), (3.7, 'A'), (3.3, 'A-'), (3.0, 'B+'), (2.7, 'B'), (2.3, 'B-'), (2.0, 'C+'), (1.7, 'C'), (1.3, 'C-'), (1.0, 'D+'), (0.7, 'D'), (0.0, 'D-')]

    # Create a list to store the letter grades
    letter_grades = []

    # Iterate through the GPA thresholds
    for threshold in thresholds:
        # Check if the GPA is greater than the current threshold
        if any(gpa > threshold[0] for gpa in grades):
            # If it is, append the corresponding letter grade to the list
            letter_grades.append(threshold[1])

    # If no letter grade was assigned, append 'E'
    if not letter_grades:
        letter_grades.append('E')

    # Return the list of letter grades
    return letter_grades

# Test the function
print(numerical_letter_grade([4.0, 3, 1.7, 2, 3.5]))