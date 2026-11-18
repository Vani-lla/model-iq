def file_name_check(file_name):
    # Split the file name into name and extension
    parts = file_name.split('.一起
    if len(parts) != 2:
        return 'No'

    name, extension = parts

    # Check if the name is not empty and starts with a letter
    if not name or not name[0].isalpha():
        return 'No'

    # Check if the extension is valid
    valid_extensions = ['txt', 'exe', 'dll']
    if extension not in valid_extensions:
        return 'No'

    # Count the number of digits in the file name
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'

    return 'Yes'