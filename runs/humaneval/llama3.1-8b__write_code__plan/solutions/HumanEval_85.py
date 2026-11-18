def add(lst):
    def is_even(num):
        return num % 2 == 0

    even_elements = [num for i, num in enumerate(lst) if is_even(num) and i % 2 != 0]
    return sum(even_elements)
