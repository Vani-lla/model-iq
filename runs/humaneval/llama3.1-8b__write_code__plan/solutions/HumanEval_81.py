import math

def numerical_letter_grade(grades):
    # Define the GPA thresholds
    thresholds = {
        4.0: 'A+',
        3.7: 'A',
        3.3: 'A-',
        3.0: 'B+',
        2.7: 'B',
        2.3: 'B-',
        2.0: 'C+',
        1.7: 'C',
        1.3: 'C-',
        1.0: 'D+',
        0.7: 'D',
        0.0: 'D-'
    }

    # Create a list to store the letter grades
    letter_grades = []

    # Iterate through the GPAs and assign the corresponding letter grades
    for gpa in grades:
        if gpa > 0:
            # Find the first threshold that is greater than the GPA
            for threshold in sorted(thresholds.keys(), reverse=True):
                if gpa >= threshold:
                    letter_grades.append(thresholds[threshold])
                    break
        else:
            # If the GPA is 0.0, assign 'E' as the letter grade
            letter_grades.append('E')

    # Return the list of letter grades
    return letter_grades

# Test the function
print(numerical_letter_grade([4.0, 3, 1.7, 2, 3.5]))