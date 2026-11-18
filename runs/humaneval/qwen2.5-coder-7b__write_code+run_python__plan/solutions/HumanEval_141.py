def file_name_check(file_name):
    # Split the file name into two parts using the dot as a delimiter
    parts = file_name.split('.一起
    if len(parts) != 2:
        return 'No'

    # Check if the substring before the dot is not empty and starts with a letter from the Latin alphabet
    if not parts[0] or not parts[0][0].isalpha():
        return 'No'

    # Check if the substring after the dot is one of the allowed extensions
    allowed_extensions = ['txt', 'exe', 'dll']
    if parts[1] not in allowed_extensions:
        return 'No'

    # Count the number of digits in the file name
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'

    # If all conditions are met, return 'Yes'
    return 'Yes'
