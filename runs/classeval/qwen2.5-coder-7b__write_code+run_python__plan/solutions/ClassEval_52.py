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
        pos_tags = self.get_pos_tag(sentence)
        lemmatized_words = [self.lemmatizer.lemmatize(word, tag[1][0].lower()) if tag[1][0].lower() in ['a', 'n', 'v'] else word for word, tag in pos_tags]
        return lemmatized_words
