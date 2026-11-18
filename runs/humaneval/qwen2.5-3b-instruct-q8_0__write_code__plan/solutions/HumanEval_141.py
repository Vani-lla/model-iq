def file_name_check(file_name):
    # Check if the file name contains exactly one dot ('.')
    if '.' not in file_name or file_name.count('.') != 1:
        return 'No'

    # Split the file name into two parts: before the dot and after the dot
    parts = file_name.split('.
')
    before_dot, after_dot = parts[0], parts[1]

    # Check if the part before the dot starts with a letter from the latin alphabet
    if not before_dot or not before_dot[0].isalpha():
        return 'No'

    # Check if the part after the dot is one of the valid extensions: ['txt', 'exe', 'dll']
    valid_extensions = ['txt', 'exe', 'dll']
    if after_dot not in valid_extensions:
        return 'No'

    # Count the number of digits in the part before the dot
    digit_count = sum(c.isdigit() for c in before_dot)

    # If all conditions are met, return 'Yes'. Otherwise, return 'No'.
    if digit_count <= 3:
        return 'Yes'
    else:
        return 'No'
