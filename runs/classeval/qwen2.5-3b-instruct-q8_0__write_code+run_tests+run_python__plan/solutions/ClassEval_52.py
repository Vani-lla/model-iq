class Lemmatization:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()

    def remove_punctuation(self, sentence):
        return sentence.translate(str.maketrans('', '', string.punctuation))

    def get_pos_tag(self, sentence):
        return pos_tag(word_tokenize(self.remove_punctuation(sentence)))

    def lemmatize_sentence(self, sentence):
        pos_tags = self.get_pos_tag(sentence)
        lemmatized_words = [self.lemmatizer.lemmatize(word, pos[0]) for word, pos in pos_tags]
        return lemmatized_words