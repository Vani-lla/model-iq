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
            rank = 1
            for i, value in enumerate(actual):
                if value == 1:
                    break
                rank += 1
            return 1 / rank if rank <= ground_truth else 0, [1 / rank if rank <= ground_truth else 0]

    @staticmethod
    def map(data):
        if isinstance(data, list):
            map_values = [MetricsCalculator2.map(item) for item in data]
            return np.mean(map_values), map_values
        else:
            actual, ground_truth = data
            relevant = 0
            precision_sum = 0
            for i, value in enumerate(actual):
                if value == 1:
                    relevant += 1
                    precision_sum += relevant / (i + 1)
            return precision_sum / ground_truth if ground_truth > 0 else 0, [precision_sum / ground_truth if ground_truth > 0 else 0]