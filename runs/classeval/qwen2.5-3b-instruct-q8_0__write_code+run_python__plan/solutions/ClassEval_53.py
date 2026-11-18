class LongestWord:
    def __init__(self):
        self.word_list = []

    def add_word(self, word):
        self.word_list.append(word)

    def find_longest_word(self, sentence):
        sentence = re.sub(f'[{re.escape(string.punctuation)}]', '', sentence)
        words = sentence.split()
        if not self.word_list:
            return ''
        longest_word = max(self.word_list, key=len)
        for word in words:
            if word == longest_word:
                return word
        return ''