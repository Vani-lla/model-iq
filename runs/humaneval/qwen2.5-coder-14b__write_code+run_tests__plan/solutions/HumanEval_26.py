from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    count_dict = {}
    for number in numbers:
        if number in count_dict:
            count_dict[number] += 1
        else:
            count_dict[number] = 1
    result = []
    for number in numbers:
        if count_dict[number] == 1:
            result.append(number)
    return result