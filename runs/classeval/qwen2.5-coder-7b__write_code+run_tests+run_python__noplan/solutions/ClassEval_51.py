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
        pe = pi_bar + (1 - pi_bar) * (k - 1) / (n - 1)
        x_bar = np.sum(np.sum(testData, axis=1) / (N * n))
        p_bar = np.sum(np.square(testData / (N * n)))
        kappa = (p_bar - pe) / (1 - pe)
        return kappa
