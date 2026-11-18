class MetricsCalculator:
    def __init__(self):
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0

    def update(self, predicted_labels, true_labels):
        for pred, actual in zip(predicted_labels, true_labels):
            if pred == actual:
                if pred == 1:
                    self.true_positives += 1
                else:
                    self.true_negatives += 1
            else:
                if pred == 1:
                    self.false_positives += 1
                else:
                    self.false_negatives += 1

    def precision(self, predicted_labels, true_labels):
        tp = self.true_positives
        fp = self.false_positives
        return tp / (tp + fp) if tp + fp > 0 else 0

    def recall(self, predicted_labels, true_labels):
        tn = self.true_negatives
        fn = self.false_negatives
        return tp / (tp + fn) if tp + fn > 0 else 0

    def f1_score(self, predicted_labels, true_labels):
        p = self.precision(predicted_labels, true_labels)
        r = self.recall(predicted_labels, true_labels)
        return 2 * p * r / (p + r) if p + r > 0 else 0

    def accuracy(self, predicted_labels, true_labels):
        tp = self.true_positives
        fp = self.false_positives
        tn = self.true_negatives
        fn = self.false_negatives
        return (tp + tn) / (tp + fp + tn + fn) if tp + fp + tn + fn > 0 else 0
