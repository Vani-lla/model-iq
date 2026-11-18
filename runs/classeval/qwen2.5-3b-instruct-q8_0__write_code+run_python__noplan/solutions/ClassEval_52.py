import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
import string

class Lemmatization:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()

    def lemmatize_sentence(self, sentence):
        sentence = sentence.translate(str.maketrans('', '', string.punctuation))
        tokens = word_tokenize(sentence)
        pos_tags = pos_tag(tokens)
        lemmatized_sentence = []
        for word, tag in pos_tags:
            if tag.startswith('NN') or tag.startswith('VB') or tag.startswith('JJ'):
                lemmatized_sentence.append(self.lemmatizer.lemmatize(word, pos=tag[2:]))
            else:
                lemmatized_sentence.append(word)
        return lemmatized_sentence

    def get_pos_tag(self, sentence):
        sentence = sentence.translate(str.maketrans('', '', string.punctuation))
        tokens = word_tokenize(sentence)
        pos_tags = pos_tag(tokens)
        return pos_tags

    def remove_punctuation(self, sentence):
        return sentence.translate(str.maketrans('', '', string.punctuation))