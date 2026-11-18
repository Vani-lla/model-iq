import re
def valid_date(date):
    # Step 1: Check if the date string is empty
    if not date:
        return False
    
    # Step 2: Check if the date string matches the format mm-dd-yyyy
    if not re.match(r'^\d{2}-\d{2}-\d{4}$', date):
        return False
    
    # Step 3: Extract the month, day, and year from the date string
    month, day, year = map(int, date.split('-'))
    
    # Step 4: Validate the month to ensure it is between 1 and 12
    if month < 1 or month > 12:
        return False
    
    # Step 5: Validate the day based on the month
    if month in {1, 3, 5, 7, 8, 10, 12}:
        if day < 1 or day > 31:
            return False
    elif month in {4, 6, 9, 11}:
        if day < 1 or day > 30:
            return False
    elif month == 2:
        if day < 1 or day > 29:
            return False
    
    # Step 6: Return True if all validations pass, otherwise return False
    return True