import re
class SplitSentence:

    def split_sentences(self, sentences_string):
        return re.split(r'(?<=[.!?]) +', sentences_string)

    def count_words(self, sentence):
        return len(re.findall(r'\b[a-zA-Z]+\b', sentence))

    def process_text_file(self, sentences_string):
        sentences = self.split_sentences(sentences_string)
        max_words = 0
        for sentence in sentences:
            word_count = self.count_words(sentence)
            if word_count > max_words:
                max_words = word_count
        return max_words