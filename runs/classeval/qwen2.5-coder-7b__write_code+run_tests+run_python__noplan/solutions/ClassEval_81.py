import math

class Statistics3:

    @staticmethod
    def median(data):
        data.sort()
        n = len(data)
        mid = n // 2
        if n % 2 == 0:
            return (data[mid - 1] + data[mid]) / 2.0
        else:
            return data[mid]

    @staticmethod
    def mode(data):
        frequency = {}
        for num in data:
            if num in frequency:
                frequency[num] += 1
            else:
                frequency[num] = 1
        max_freq = max(frequency.values())
        mode = [num for num, freq in frequency.items() if freq == max_freq]
        return mode

    @staticmethod
    def correlation(x, y):
        n = len(x)
        mean_x = sum(x) / n
        mean_y = sum(y) / n
        covariance = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n)) / n
        std_dev_x = math.sqrt(sum((x[i] - mean_x) ** 2 for i in range(n)) / n)
        std_dev_y = math.sqrt(sum((y[i] - mean_y) ** 2 for i in range(n)) / n)
        return covariance / (std_dev_x * std_dev_y)

    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def correlation_matrix(data):
        n = len(data)
        corr_matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                corr_matrix[i][j] = Statistics3.correlation(data[i], data[j])
        return corr_matrix

    @staticmethod
    def standard_deviation(data):
        mean = sum(data) / len(data)
        variance = sum((x - mean) ** 2 for x in data) / len(data)
        return math.sqrt(variance)

    @staticmethod
    def z_score(data):
        mean = sum(data) / len(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(x - mean) / std_dev for x in data]