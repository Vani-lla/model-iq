def file_name_check(file_name):
    if len([char for char in file_name if char.isdigit()]) > 3:
        return 'No'
    if '.' not in file_name:
        return 'No'
    if not file_name[:file_name.index('.')].isalpha():
        return 'No'
    extension = file_name[file_name.index('.')+1:]
    valid_extensions = ['txt', 'exe', 'dll']
    if extension not in valid_extensions:
        return 'No'
    return 'Yes'