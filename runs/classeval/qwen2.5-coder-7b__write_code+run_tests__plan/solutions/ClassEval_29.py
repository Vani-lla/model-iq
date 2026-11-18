from collections import Counter


class DataStatistics:
    def mean(self, data):
        return round(sum(data) / len(data), 2)

    def median(self, data):
        sorted_data = sorted(data)
        n = len(sorted_data)
        if n % 2 == 1:
            return round(sorted_data[n // 2], 2)
        else:
            return round((sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2, 2)

    def mode(self, data):
        count = Counter(data)
        max_count = max(count.values())
        return [num for num, freq in count.items() if freq == max_count]