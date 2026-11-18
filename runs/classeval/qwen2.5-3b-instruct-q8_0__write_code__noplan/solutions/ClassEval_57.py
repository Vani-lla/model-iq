class MetricsCalculator2:
    @staticmethod
    def mrr(data):
        if isinstance(data, list):
            recalls = [1.0 if all(actual[:gt_num] == [1] * gt_num) else 0.0 for actual, gt_num in data]
            return np.mean(recalls), recalls
        else:
            recalls = [1.0 if all(actual[:gt_num] == [1] * gt_num) else 0.0 for actual, gt_num in data]
            return np.mean(recalls), recalls

    @staticmethod
    def map(data):
        if isinstance(data, list):
            precisions = [[1.0 if actual[i] == 1 else 0.0 for i in range(gt_num)] for actual, gt_num in data]
            aps = [np.mean(precisions[i]) for i in range(len(data))]
            return np.mean(aps), aps
        else:
            precisions = [[1.0 if actual[i] == 1 else 0.0 for i in range(gt_num)] for actual, gt_num in data]
            aps = [np.mean(precisions[i]) for i in range(len(data))]
            return np.mean(aps), aps
