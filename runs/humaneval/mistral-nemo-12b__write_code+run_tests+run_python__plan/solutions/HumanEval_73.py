def smallest_change(arr):
    def is_palindrome(arr):
        return arr == arr[::-1]

    changes = 0
    for i in range(len(arr) // 2):
        if arr[i] != arr[-i - 1]:
            changes += 1

    return changes