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
        return np.round(np.var(self.data, ddof=1), 2)

    def get_std_deviation(self):
        return np.round(np.std(self.data, ddof=1), 2)

    def get_correlation(self):
        return np.corrcoef(self.data, self.data)[0, 1]