class Statistics3:
    @staticmethod
    def median(data):
        data.sort()
        n = len(data)
        if n % 2 == 1:
            return data[n//2]
        else:
            return (data[n//2 - 1] + data[n//2]) / 2

    @staticmethod
    def mode(data):
        from collections import Counter
        count = Counter(data)
        max_count = max(count.values())
        mode = [k for k, v in count.items() if v == max_count]
        return mode

    @staticmethod
    def correlation(x, y):
        x_mean = sum(x) / len(x)
        y_mean = sum(y) / len(y)
        numerator = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, y))
        denominator_x = sum((xi - x_mean) ** 2 for xi in x)
        denominator_y = sum((yi - y_mean) ** 2 for yi in y)
        return numerator / (math.sqrt(denominator_x) * math.sqrt(denominator_y))

    @staticmethod
    def mean(data):
        return sum(data) / len(data)

    @staticmethod
    def correlation_matrix(data):
        n = len(data)
        correlation_matrix = [[Statistics3.correlation(data[i], data[j]) for j in range(n)] for i in range(n)]
        return correlation_matrix

    @staticmethod
    def standard_deviation(data):
        mean = Statistics3.mean(data)
        return math.sqrt(sum((xi - mean) ** 2 for xi in data) / len(data))

    @staticmethod
    def z_score(data):
        mean = Statistics3.mean(data)
        std_dev = Statistics3.standard_deviation(data)
        return [(xi - mean) / std_dev for xi in data]