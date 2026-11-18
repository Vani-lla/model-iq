import math

class Statistics3:

    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def standard_deviation(data):
        mean_value = Statistics3.mean(data)
        return math.sqrt(sum((x - mean_value) ** 2 for x in data) / len(data))

    @staticmethod
    def z_score(data):
        mean_value = Statistics3.mean(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(x - mean_value) / std_dev for x in data]

    @staticmethod
    def mode(data):
        frequency = {}
        for x in data:
            if x in frequency:
                frequency[x] += 1
            else:
                frequency[x] = 1
        max_freq = max(frequency.values())
        return [x for x, freq in frequency.items() if freq == max_freq]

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
        std_dev_x = Statistics3.standard_deviation(x)
        std_dev_y = Statistics3.standard_deviation(y)
        return sum((x_i - mean_x) * (y_i - mean_y) for x_i, y_i in zip(x, y)) / (len(x) * std_dev_x * std_dev_y)

    @staticmethod
    def correlation_matrix(data):
        n = len(data)
        correlation_matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                correlation_matrix[i][j] = Statistics3.correlation(data[i], data[j])
                correlation_matrix[j][i] = correlation_matrix[i][j]
        return correlation_matrix
