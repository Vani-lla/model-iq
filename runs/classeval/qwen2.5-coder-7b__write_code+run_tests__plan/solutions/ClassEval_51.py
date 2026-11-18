import numpy as np

class KappaCalculator:

    @staticmethod
    def kappa(testData, k):
        # Calculate the total number of ratings
        total_ratings = np.sum(testData)
        # Calculate the total number of pairs of ratings
        total_pairs = total_ratings * (total_ratings - 1) / 2
        # Calculate the observed agreement
        observed_agreement = np.sum(np.diag(testData) * (testData.sum(axis=1) - 1)) / total_pairs
        # Calculate the expected agreement
        expected_agreement = (testData.sum(axis=1) * (testData.sum(axis=1) - 1)).sum() / (total_ratings * (total_ratings - 1))
        # Calculate the kappa coefficient
        kappa = (observed_agreement - expected_agreement) / (1 - expected_agreement)
        return kappa

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        # Calculate the total number of ratings
        total_ratings = testData.sum()
        # Calculate the total number of pairs of ratings
        total_pairs = total_ratings * (total_ratings - 1) / 2
        # Calculate the observed agreement
        observed_agreement = np.sum(np.diag(testData) * (testData.sum(axis=1) - 1)) / total_pairs
        # Calculate the expected agreement
        expected_agreement = (testData.sum(axis=1) * (testData.sum(axis=1) - 1)).sum() / (total_ratings * (total_ratings - 1))
        # Calculate the kappa coefficient
        kappa = (observed_agreement - expected_agreement) / (1 - expected_agreement)
        return kappa
