import re
from collections import Counter

class NLPDataProcessor2:

    def process_data(self, string_list):
        words_list = []
        for string in string_list:
            cleaned_string = re.sub(r'[^a-zA-Z ]', '', string).lower()
            words = cleaned_string.split()
            words_list.append(words)
        return words_list

    def calculate_word_frequency(self, words_list):
        word_counter = Counter()
        for words in words_list:
            word_counter.update(words)
        top_5_words = dict(word_counter.most_common(5))
        return top_5_words

    def process(self, string_list):
        words_list = self.process_data(string_list)
        return self.calculate_word_frequency(words_list)