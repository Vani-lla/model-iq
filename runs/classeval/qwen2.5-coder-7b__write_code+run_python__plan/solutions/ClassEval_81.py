import math

class Statistics3:
    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def standard_deviation(data):
        mean_val = Statistics3.mean(data)
        return math.sqrt(sum((x - mean_val) ** 2 for x in data) / len(data))

    @staticmethod
    def z_score(data):
        mean_val = Statistics3.mean(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(x - mean_val) / std_dev for x in data]

    @staticmethod
    def mode(data):
        from collections import Counter
        count = Counter(data)
        max_count = max(count.values())
        return [x for x, c in count.items() if c == max_count]

    @staticmethod
    def median(data):
        sorted_data = sorted(data)
        n = len(sorted_data)
        if n % 2 == 1:
            return sorted_data[n // 2]
        else:
            return (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2

    @staticmethod
    def correlation(x, y):
        mean_x = Statistics3.mean(x)
        mean_y = Statistics3.mean(y)
        cov = sum((x_i - mean_x) * (y_i - mean_y) for x_i, y_i in zip(x, y)) / len(x)
        std_dev_x = Statistics3.standard_deviation(x)
        std_dev_y = Statistics3.standard_deviation(y)
        return cov / (std_dev_x * std_dev_y)

    @staticmethod
    def correlation_matrix(data):
        n = len(data)
        corr_matrix = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                corr_matrix[i][j] = Statistics3.correlation(data[i], data[j])
                corr_matrix[j][i] = corr_matrix[i][j]
        return corr_matrix
