class DataStatistics2:

    def __init__(self, data):
        self.data = np.array(data)

    def get_sum(self):
        return np.sum(self.data)

    def get_min(self):
        return np.min(self.data)

    def get_max(self):
        return np.max(self.data)

    def get_variance(self):
        mean = np.mean(self.data)
        variance = np.var(self.data, ddof=1)
        return round(variance, 2)

    def get_std_deviation(self):
        std_deviation = np.std(self.data, ddof=1)
        return round(std_deviation, 2)

    def get_correlation(self):
        correlation = np.corrcoef(self.data, self.data)[0, 1]
        return round(correlation, 2)