def change_base(x: int, base: int) -> str:
    if base < 2 or base > 9:
        raise ValueError("Base must be between 2 and 9, inclusive.")
    
    if x == 0:
        return "0"
    
    result = ""
    while x > 0:
        remainder = x % base
        result += str(remainder)
        x //= base
    
    return result[::-1]