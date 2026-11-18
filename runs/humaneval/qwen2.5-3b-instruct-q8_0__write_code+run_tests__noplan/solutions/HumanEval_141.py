def file_name_check(file_name):
    valid = False
    if len([char for char in file_name if char.isdigit()]) > 3:
        return 'No'
    if '.' not in file_name:
        return 'No'
    parts = file_name.split('.
    if not file_name[0].isalpha():
        return 'No'
    extensions = ['txt', 'exe', 'dll']
    if file_name.split('.')[1] not in extensions:
        return 'No'
    return 'Yes'