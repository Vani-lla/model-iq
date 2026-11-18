def change_base(x: int, base: int):
    if not isinstance(x, int) or not isinstance(base, int) or base < 2 or base > 9:
        raise ValueError("Input must be a non-negative integer and base must be between 2 and 9.")

    if base != 10:
        x = int(str(x), base)

    return str(x).zfill(10) if base == 1 else str(x).zfill(10)[2:]

# Test cases
print(change_base(8, 3))  # '22'
print(change_base(8, 2))  # '1000'
print(change_base(7, 2))  # '111'
