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
        xi = np.sum(np.square(testData), axis=1) / (n * (n - 1))
        xi_bar = np.sum(xi) / N
        kappa = (pi_bar - xi_bar) / (1 - pi_bar)
        return kappa
