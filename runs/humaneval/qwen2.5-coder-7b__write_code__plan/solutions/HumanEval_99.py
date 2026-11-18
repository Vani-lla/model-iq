def closest_integer(value):
    # Parse the input
    number = float(value)

    # Determine rounding direction
    if number % 1 == 0.5:
        if number > 0:
            return int(number) + 1
        else:
            return int(number) - 1
    else:
        return round(number)

# Test cases
print(closest_integer("10"))  # Output: 10
print(closest_integer("15.3"))  # Output: 15
print(closest_integer("14.5"))  # Output: 15
print(closest_integer("-14.5"))  # Output: -15