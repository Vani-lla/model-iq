import math
def truncate_number(number: float) -> float:
    integer_part = math.floor(number)
    decimal_part = number - integer_part
    return decimal_part