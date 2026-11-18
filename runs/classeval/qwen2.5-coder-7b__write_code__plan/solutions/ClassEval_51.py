import numpy as np

class KappaCalculator:
    @staticmethod
    def kappa(testData, k):
        p_o = np.trace(testData) / np.sum(testData)
        p_e = np.sum(np.sum(testData, axis=1) ** 2) / (k * np.sum(testData) ** 2)
        return (p_o - p_e) / (1 - p_e)

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        P = np.sum(np.sum(testData, axis=1) ** 2) / (N * k * (k + 1))
        P_e = (k * (k + 1) - 1) / (N * k * (k + 1))
        return (P - P_e) / (1 - P_e)
