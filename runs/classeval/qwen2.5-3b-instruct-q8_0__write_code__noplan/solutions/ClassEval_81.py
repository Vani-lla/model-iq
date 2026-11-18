class Statistics3:
    @staticmethod
    def median(data):
        sorted_data = sorted(data)
        n = len(sorted_data)
        if n % 2 == 1:
            return sorted_data[n // 2]
        else:
            return (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2

    @staticmethod
    def mode(data):
        from collections import Counter
        count = Counter(data)
        max_count = max(count.values())
        mode = [k for k, v in count.items() if v == max_count]
        return mode

    @staticmethod
    def correlation(x, y):
        mean_x = sum(x) / len(x)
        mean_y = sum(y) / len(y)
        std_x = math.sqrt(sum((i - mean_x) ** 2 for i in x) / len(x))
        std_y = math.sqrt(sum((i - mean_y) ** 2 for i in y) / len(y))
        numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(len(x)))
        denominator = std_x * std_y * len(x)
        return numerator / denominator

    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def correlation_matrix(data):
        import numpy as np
        means = np.array([Statistics3.mean(col) for col in zip(*data)])
        stds = np.array([Statistics3.standard_deviation(col) for col in zip(*data)])
        corr_matrix = np.array([[Statistics3.correlation(data[i], data[j]) for j in range(len(data))] for i in range(len(data))])
        return corr_matrix / np.outer(stds, stds)

    @staticmethod
    def standard_deviation(data):
        mean = Statistics3.mean(data)
        return math.sqrt(sum((i - mean) ** 2 for i in data) / len(data))

    @staticmethod
    def z_score(data):
        mean = Statistics3.mean(data)
        std = Statistics3.standard_deviation(data)
        return [(i - mean) / std for i in data]
