def order_by_points(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(abs(n)))

    # Step 1 & 2: Pair each number with its calculated digit sum
    paired_nums = [(num, digit_sum(num)) for num in nums]

    # Step 3: Sort the list of pairs
    sorted_pairs = sorted(paired_nums, key=lambda x: (x[1], nums.index(x[0])))

    # Step 4: Extract the numbers from the sorted pairs
    sorted_nums = [num for num, _ in sorted_pairs]

    return sorted_nums