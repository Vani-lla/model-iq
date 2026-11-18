def skjkasdkd(lst):
    def is_prime(n):
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    filtered_lst = [num for num in lst if is_prime(num)]
    if not filtered_lst:
        return 0
    largest_prime = max(filtered_lst)
    return sum(int(digit) for digit in str(largest_prime))