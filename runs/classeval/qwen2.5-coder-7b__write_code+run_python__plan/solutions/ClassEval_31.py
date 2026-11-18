import math

class DataStatistics4:

    @staticmethod
    def correlation_coefficient(data1, data2):
        n = len(data1)
        mean1 = sum(data1) / n
        mean2 = sum(data2) / n
        covariance = sum((x - mean1) * (y - mean2) for x, y in zip(data1, data2)) / n
        std_dev1 = math.sqrt(sum((x - mean1) ** 2 for x in data1) / n)
        std_dev2 = math.sqrt(sum((y - mean2) ** 2 for y in data2) / n)
        return covariance / (std_dev1 * std_dev2)

    @staticmethod
    def skewness(data):
        n = len(data)
        mean = sum(data) / n
        variance = sum((x - mean) ** 2 for x in data) / n
        std_dev = math.sqrt(variance)
        skewness = sum((x - mean) ** 3 for x in data) * n / ((n - 1) * (n - 2) * std_dev ** 3)
        return skewness

    @staticmethod
    def kurtosis(data):
        n = len(data)
        mean = sum(data) / n
        variance = sum((x - mean) ** 2 for x in data) / n
        std_dev = math.sqrt(variance)
        kurtosis = sum((x - mean) ** 4 for x in data) * n / ((n - 1) * (n - 2) * (n - 3) * std_dev ** 4) - 3
        return kurtosis

    @staticmethod
    def pdf(data, mu, sigma):
        return [math.exp(-(x - mu) ** 2 / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi)) for x in data]