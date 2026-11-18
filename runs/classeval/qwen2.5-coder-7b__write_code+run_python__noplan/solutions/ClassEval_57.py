import numpy as np


class MetricsCalculator2:
    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        if isinstance(data, list):
            mrr_values = []
            for item in data:
                mrr_values.append(MetricsCalculator2.mrr(item)[0])
            return np.mean(mrr_values), mrr_values
        else:
            actual, ground_truth = data
            rank = 1
            for i in range(len(actual)):
                if actual[i] == 1:
                    return 1 / rank
                rank += 1
            return 0, [0]

    @staticmethod
    def map(data):
        if isinstance(data, list):
            map_values = []
            for item in data:
                map_values.append(MetricsCalculator2.map(item)[0])
            return np.mean(map_values), map_values
        else:
            actual, ground_truth = data
            relevant = sum(actual)
            if relevant == 0:
                return 0, [0]
            precision = 0
            ap = 0
            rank = 1
            for i in range(len(actual)):
                if actual[i] == 1:
                    precision += 1 / rank
                    ap += precision / relevant
                rank += 1
            return ap / relevant, [ap / relevant]