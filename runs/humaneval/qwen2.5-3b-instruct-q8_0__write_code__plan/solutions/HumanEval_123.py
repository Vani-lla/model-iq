def get_odd_collatz(n):
    def collatz_sequence(x):
        sequence = [x]
        while x != 1:
            if x % 2 == 0:
                x = x // 2
            else:
                x = 3 * x + 1
            sequence.append(x)
        return sequence

    odd_numbers = [num for num in collatz_sequence(n) if num % 2 != 0]
    return sorted(odd_numbers)
