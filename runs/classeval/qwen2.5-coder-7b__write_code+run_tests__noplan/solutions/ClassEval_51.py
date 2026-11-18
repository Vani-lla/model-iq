import numpy as np

class KappaCalculator:

    @staticmethod
    def kappa(testData, k):
        p0 = np.sum(np.diag(testData)) / np.sum(testData)
        pe = np.sum(np.square(np.sum(testData, axis=1) / np.sum(testData)))
        kappa = (p0 - pe) / (1 - pe)
        return kappa

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        pi = np.sum(testData, axis=0) / (N * n)
        pi_bar = np.sum(np.square(pi))
        pe = pi_bar + (n - 1) * (np.sum(np.square(testData / N)) - pi_bar) / (n - 1)
        p0 = np.sum(np.diag(testData)) / (N * n)
        kappa = (p0 - pe) / (1 - pe)
        return kappa
