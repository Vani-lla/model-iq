class Lemmatization:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()

    def remove_punctuation(self, sentence):
        return sentence.translate(str.maketrans('', '', string.punctuation))

    def get_pos_tag(self, sentence):
        sentence = self.remove_punctuation(sentence)
        return pos_tag(word_tokenize(sentence))

    def lemmatize_sentence(self, sentence):
        pos_tags = self.get_pos_tag(sentence)
        lemmatized_words = []
        for word, tag in pos_tags:
            if tag.startswith('J'):
                lemmatized_words.append(self.lemmatizer.lemmatize(word, 'a'))
            elif tag.startswith('V'):
                lemmatized_words.append(self.lemmatizer.lemmatize(word, 'v'))
            elif tag.startswith('N'):
                lemmatized_words.append(self.lemmatizer.lemmatize(word, 'n'))
            elif tag.startswith('R'):
                lemmatized_words.append(self.lemmatizer.lemmatize(word, 'r'))
            else:
                lemmatized_words.append(word)
        return lemmatized_words
