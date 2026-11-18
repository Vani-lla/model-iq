import numpy as np

class KappaCalculator:

    @staticmethod
    def kappa(testData, k):
        n = len(testData)
        p_o = sum([testData[i][i] for i in range(k)]) / (n * k)
        p_e = sum([sum([testData[i][j] * testData[j][i] for j in range(k)]) for i in range(k)]) / (n * n * k * k)
        return (p_o - p_e) / (1 - p_e)

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        p = np.array(testData) / n
        p_bar = np.mean(p, axis=0)
        p_bar_sq = p_bar ** 2
        p_bar_sum_sq = np.sum(p_bar) ** 2
        p_sq = p ** 2
        p_sum_sq = np.sum(p, axis=1) ** 2
        return (N * np.sum(p_bar_sq + p_bar - 2 * p_bar_sum_sq / N) - np.sum(p_sum_sq - 2 * p_sq)) / (N * (k - 1) ** 2)