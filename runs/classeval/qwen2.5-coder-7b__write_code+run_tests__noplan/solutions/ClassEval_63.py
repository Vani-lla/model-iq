import re
from collections import Counter


class NLPDataProcessor2:
    def process_data(self, string_list):
        words_list = []
        for string in string_list:
            cleaned_string = re.sub(r'[^a-zA-Z ]', '', string).lower()
            words_list.append(cleaned_string.split())
        return words_list

    def calculate_word_frequency(self, words_list):
        word_frequency = Counter()
        for word_list in words_list:
            word_frequency.update(word_list)
        return word_frequency.most_common(5)

    def process(self, string_list):
        words_list = self.process_data(string_list)
        word_frequency = self.calculate_word_frequency(words_list)
        return dict(word_frequency)
