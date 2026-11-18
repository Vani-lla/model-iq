import numpy as np


class MetricsCalculator2:
    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        if isinstance(data, list):
            mrr_values = [MetricsCalculator2.mrr(item) for item in data]
            return np.mean(mrr_values), mrr_values
        else:
            actual, ground_truth = data
            rank = next((i + 1 for i, x in enumerate(actual) if x == 1), None)
            if rank is not None and rank <= ground_truth:
                return 1.0 / rank, [1.0]
            else:
                return 0.0, [0.0]

    @staticmethod
    def map(data):
        if isinstance(data, list):
            map_values = [MetricsCalculator2.map(item) for item in data]
            return np.mean(map_values), map_values
        else:
            actual, ground_truth = data
            relevant = sum(actual[:i + 1] for i, x in enumerate(actual) if x == 1)
            precision = relevant / sum(1 for x in actual if x == 1)
            return precision, [precision]