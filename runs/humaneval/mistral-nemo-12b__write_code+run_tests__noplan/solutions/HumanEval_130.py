def tri(n):
    if n == 1:
        return [3]
    elif n == 2:
        return [1, 3]
    else:
        tri_nums = [1, 3]
        for i in range(2, n + 1):
            if i % 2 == 0:
                tri_nums.append(1 + i // 2)
            else:
                tri_nums.append(tri_nums[i - 1] + tri_nums[i - 2] + tri_nums[i + 1])
        return tri_nums
