def sort_numbers(numbers: str) -> str:
    numbers_list = [int(num) if num.isdigit() else {'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9}[num] for num in numbers.split(' ')]
    return ' '.join([str(num) for num in sorted(numbers_list)])