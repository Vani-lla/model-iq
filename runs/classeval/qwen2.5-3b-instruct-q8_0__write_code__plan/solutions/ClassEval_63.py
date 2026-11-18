import re
from collections import Counter

class NLPDataProcessor2:
    def process_data(self, string_list):
        cleaned_list = []
        for string in string_list:
            cleaned_string = re.sub(r'[^a-zA-Z ]', '', string.lower())
            cleaned_list.append(cleaned_string.split())
        return cleaned_list

    def calculate_word_frequency(self, words_list):
        word_counts = Counter()
        for word_list in words_list:
            word_counts.update(word_list)
        return dict(word_counts.most_common(5))

    def process(self, string_list):
        cleaned_list = self.process_data(string_list)
        word_frequency = self.calculate_word_frequency(cleaned_list)
        return word_frequency