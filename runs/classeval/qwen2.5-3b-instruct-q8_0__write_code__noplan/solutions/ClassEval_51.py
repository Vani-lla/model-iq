class KappaCalculator:
    @staticmethod
    def kappa(testData, k):
        import numpy as np
        if k != testData.shape[0] or k != testData.shape[1]:
            raise ValueError('The number of categories and the number of dimensions must be equal.')
        counts = np.sum(testData, axis=1)
        total = np.sum(testData)
        expected = np.outer(counts, np.sum(testData, axis=0)) / total
        kappa = (np.sum(testData) - np.sum(expected)) / (total - np.sum(expected))
        return kappa

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        import numpy as np
        if n != testData.shape[1]:
            raise ValueError('The number of raters must match the number of categories.')
        counts = np.sum(testData, axis=0)
        expected = np.outer(counts, np.sum(testData, axis=1)) / N
        kappa = (np.sum(testData) - np.sum(expected)) / (N * (np.sum(testData) - np.sum(expected)))
        return kappa