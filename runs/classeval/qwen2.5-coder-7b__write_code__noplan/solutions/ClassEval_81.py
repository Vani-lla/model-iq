import math

class Statistics3:
    @staticmethod
    def median(data):
        data.sort()
        n = len(data)
        if n % 2 == 1:
            return data[n // 2]
        else:
            return (data[n // 2 - 1] + data[n // 2]) / 2.0

    @staticmethod
    def mode(data):
        frequency = {}
        for item in data:
            if item in frequency:
                frequency[item] += 1
            else:
                frequency[item] = 1
        max_count = max(frequency.values())
        mode = [key for key, count in frequency.items() if count == max_count]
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
        matrix = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                matrix[i][j] = Statistics3.correlation(data[i], data[j])
        return matrix

    @staticmethod
    def standard_deviation(data):
        mean = Statistics3.mean(data)
        return math.sqrt(sum((x - mean) ** 2 for x in data) / len(data))

    @staticmethod
    def z_score(data):
        mean = Statistics3.mean(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(x - mean) / std_dev for x in data]