import numpy as np


class MetricsCalculator2:
    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        if isinstance(data, list):
            mrr_values = [MetricsCalculator2.mrr(item)[0] for item in data]
            return np.mean(mrr_values), mrr_values
        else:
            actual, ground_truth = data
            rank = 1
            reciprocal_rank = 0
            for i, value in enumerate(actual):
                if value == 1:
                    reciprocal_rank = 1 / (i + 1)
                    break
            return reciprocal_rank, [reciprocal_rank]

    @staticmethod
    def map(data):
        if isinstance(data, list):
            map_values = [MetricsCalculator2.map(item)[0] for item in data]
            return np.mean(map_values), map_values
        else:
            actual, ground_truth = data
            relevant = sum(actual)
            precision = 0
            ap = 0
            for i, value in enumerate(actual):
                if value == 1:
                    precision += (i + 1) / (i + 1)
            ap = precision / relevant
            return ap, [ap]