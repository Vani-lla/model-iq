import nltk
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
import string

nltk.download('averaged_perceptron_tagger')
nltk.download('punkt')
nltk.download('wordnet')

class Lemmatization:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()

    def remove_punctuation(self, sentence):
        return sentence.translate(str.maketrans('', '', string.punctuation))

    def get_pos_tag(self, sentence):
        return pos_tag(word_tokenize(self.remove_punctuation(sentence)))

    def lemmatize_sentence(self, sentence):
        return [self.lemmatizer.lemmatize(word) for word, tag in self.get_pos_tag(sentence)]
