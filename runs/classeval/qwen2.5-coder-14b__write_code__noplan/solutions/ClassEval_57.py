import numpy as np

class MetricsCalculator2:
    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        if isinstance(data, tuple):
            data = [data]
        mrr_values = []
        for actual, ground_truth in data:
            actual = np.array(actual)
            sorted_indices = np.argsort(actual)[::-1]
            reciprocal_ranks = 1.0 / (np.where(sorted_indices < ground_truth)[0] + 1)
            mrr_values.append(np.mean(reciprocal_ranks))
        return np.mean(mrr_values), mrr_values

    @staticmethod
    def map(data):
        if isinstance(data, tuple):
            data = [data]
        map_values = []
        for actual, ground_truth in data:
            actual = np.array(actual)
            sorted_indices = np.argsort(actual)[::-1]
            precision_values = []
            relevant_count = 0
            for i in range(len(sorted_indices)):
                if sorted_indices[i] < ground_truth:
                    relevant_count += 1
                    precision_values.append(relevant_count / (i + 1))
            map_values.append(np.mean(precision_values))
        return np.mean(map_values), map_values