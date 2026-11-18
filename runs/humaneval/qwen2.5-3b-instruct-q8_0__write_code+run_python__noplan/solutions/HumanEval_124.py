def valid_date(date):
    import re
    date_pattern = re.compile(r'^(0?[1-9]|1[012])-((0?[13578])|(1[02]))-(0?[1-9]|1[012])|((0?[1-9])|(1[0-2]))-(0?[1-9]|[12][0-9]|30)-(0?[1-9]|0?[0-9])|((0?[13578])|(1[02]))-(29)-((0?[2468][048])|(1[2468])|(0?[13579]))$', re.IGNORECASE)
    if not date_pattern.match(date):
        return False
    month_days = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    month, day, year = map(int, date.split('-'))
    if month not in month_days or day < 1 or day > month_days[month]:
        return False
    return True