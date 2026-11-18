from collections import Counter

class DataStatistics:
    def mean(self, data):
        return round(sum(data) / len(data), 2)

    def median(self, data):
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 1:
            return round(sorted_data[mid], 2)
        else:
            return round((sorted_data[mid - 1] + sorted_data[mid]) / 2, 2)

    def mode(self, data):
        counter = Counter(data)
        max_freq = max(counter.values())
        modes = [key for key, freq in counter.items() if freq == max_freq]
        return modes