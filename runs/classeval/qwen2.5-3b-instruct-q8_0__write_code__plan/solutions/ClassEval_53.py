import re
import string

class LongestWord:
    def __init__(self):
        self.word_list = []

    def add_word(self, word):
        self.word_list.append(word)

    def find_longest_word(self, sentence):
        # Remove punctuation marks
        sentence = re.sub(f'[{re.escape(string.punctuation)}]', '', sentence)
        # Split the sentence into a list of words
        words = sentence.split()
        # Check if the list of words is empty
        if not words:
            return ''
        # Find the longest word that is in the word list
        longest_word = max(words, key=lambda word: word if word in self.word_list else 0)
        return longest_word