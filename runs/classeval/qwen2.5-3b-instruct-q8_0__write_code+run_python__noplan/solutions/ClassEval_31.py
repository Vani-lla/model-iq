class DataStatistics4:
    @staticmethod
    def correlation_coefficient(data1, data2):
        import numpy as np
        return np.corrcoef(data1, data2)[0, 1]

    @staticmethod
    def skewness(data):
        import numpy as np
        return np.mean((data - np.mean(data)) ** 3) / np.std(data) ** 3

    @staticmethod
    def kurtosis(data):
        import numpy as np
        return np.mean((data - np.mean(data)) ** 4) / np.std(data) ** 4 - 3

    @staticmethod
    def pdf(data, mu, sigma):
        import numpy as np
        return (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((data - mu) / sigma) ** 2)