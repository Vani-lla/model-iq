def file_name_check(file_name):
    if file_name.count('.') != 1:
        return 'No'
    if not file_name.split('.')[0][0].isalpha():
        return 'No'
    if file_name.split('.')[1] not in ['txt', 'exe', 'dll']:
        return 'No'
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'
    return 'Yes'