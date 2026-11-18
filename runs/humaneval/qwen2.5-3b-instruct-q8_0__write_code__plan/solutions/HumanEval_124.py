def valid_date(date):
    import re
    # Step 1: Split the input date string into month, day, and year components.
    month, day, year = map(int, date.split('-'))

    # Step 2: Check if the date string is empty.
    if not date:
        return False

    # Step 3: Validate the month (ensure it is between 1 and 12).
    if month < 1 or month > 12:
        return False

    # Step 4: Validate the day based on the month and year.
    if month in [1, 3, 5, 7, 8, 10, 12]:
        if day < 1 or day > 31:
            return False
    elif month in [4, 6, 9, 11]:
        if day < 1 or day > 30:
            return False
    elif month == 2:
        if day < 1 or day > 29:
            return False

    # Step 5: Ensure the date string is in the correct format (mm-dd-yyyy).
    if re.match(r'^[0-9]{1,2}-[0-9]{1,2}-[0-9]{4}$', date) is None:
        return False

    # Step 6: Return True if all validations pass, otherwise return False.
    return True