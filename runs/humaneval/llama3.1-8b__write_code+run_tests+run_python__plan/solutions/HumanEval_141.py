import re

def file_name_check(file_name):
    # Split the file name into two parts
    name, extension = file_name.split('.')

    # Check the substring before the dot
    if not name[0].isalpha() or not name.isalpha():
        return 'No'

    # Check the substring after the dot
    if extension not in ['txt', 'exe', 'dll']:
        return 'No'

    # Count the number of digits in the file name
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'

    return 'Yes'
