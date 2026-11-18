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
        corr = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(len(x))) / (len(x) * std_x * std_y)
        return corr

    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def correlation_matrix(data):
        n = len(data)
        corr_matrix = [[Statistics3.correlation(data[i], data[j]) for j in range(n)] for i in range(n)]
        return corr_matrix

    @staticmethod
    def standard_deviation(data):
        mean = Statistics3.mean(data)
        return math.sqrt(sum((i - mean) ** 2 for i in data) / len(data))

    @staticmethod
    def z_score(data):
        mean = Statistics3.mean(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(i - mean) / std_dev for i in data]