import numpy as np


class MetricsCalculator2:
    def __init__(self):
        pass

    @staticmethod
    def mrr(data):
        if isinstance(data, list):
            mrr_values = []
            precisions = []
            for item in data:
                mrr_value, precision = MetricsCalculator2.mrr(item)
                mrr_values.append(mrr_value)
                precisions.append(precision)
            return np.mean(mrr_values), precisions
        else:
            actual, ground_truth_num = data
            rank = 1
            for i, value in enumerate(actual):
                if value == 1:
                    break
                rank += 1
            if rank > ground_truth_num:
                return 0, [0]
            return 1 / rank, [1 / rank]

    @staticmethod
    def map(data):
        if isinstance(data, list):
            map_values = []
            precisions = []
            for item in data:
                map_value, precision = MetricsCalculator2.map(item)
                map_values.append(map_value)
                precisions.append(precision)
            return np.mean(map_values), precisions
        else:
            actual, ground_truth_num = data
            relevant = sum(actual)
            if relevant == 0:
                return 0, [0]
            precision = 0
            ap = 0
            for i, value in enumerate(actual):
                if value == 1:
                    precision += (i + 1) / (i + 1)
            ap = precision / relevant
            return ap, [ap]