class MetricsCalculator:
    def __init__(self):
        self.true_positives = 0
        self.false_positives = 0
        self.false_negatives = 0
        self.true_negatives = 0

    def update(self, predicted_labels, true_labels):
        for pred, true in zip(predicted_labels, true_labels):
            if pred == true:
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
        true_positives = self.true_positives
        false_positives = self.false_positives
        precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) != 0 else 0
        return precision

    def recall(self, predicted_labels, true_labels):
        true_positives = self.true_positives
        false_negatives = self.false_negatives
        recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) != 0 else 0
        return recall

    def f1_score(self, predicted_labels, true_labels):
        precision = self.precision(predicted_labels, true_labels)
        recall = self.recall(predicted_labels, true_labels)
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) != 0 else 0
        return f1_score

    def accuracy(self, predicted_labels, true_labels):
        true_positives = self.true_positives
        false_positives = self.false_positives
        false_negatives = self.false_negatives
        true_negatives = self.true_negatives
        accuracy = (true_positives + true_negatives) / (true_positives + false_positives + false_negatives + true_negatives) if (true_positives + false_positives + false_negatives + true_negatives) != 0 else 0
        return accuracy