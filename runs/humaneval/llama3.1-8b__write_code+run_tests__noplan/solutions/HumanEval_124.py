def valid_date(date):
    if not date:
        return False
    month, day, year = date.split('-')
    if not (1 <= int(month) <= 12):
        return False
    if month in ['1', '3', '5', '7', '8', '10', '12'] and not (1 <= int(day) <= 31):
        return False
    if month in ['4', '6', '9', '11'] and not (1 <= int(day) <= 30):
        return False
    if month == '2' and not (1 <= int(day) <= 29):
        return False
    return True