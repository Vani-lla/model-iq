import re


class NLPDataProcessor:
    def construct_stop_word_list(self):
        return ['a', 'an', 'the']

    def remove_stop_words(self, string_list, stop_word_list):
        return [word for word in string_list if word not in stop_word_list]

    def process(self, string_list):
        stop_word_list = self.construct_stop_word_list()
        return [self.remove_stop_words(sentence.split(), stop_word_list) for sentence in string_list]