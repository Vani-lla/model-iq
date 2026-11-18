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

    def lemmatize_sentence(self, sentence):
        tokens = self.remove_punctuation(sentence)
        tokens = word_tokenize(tokens)
        pos_tags = pos_tag(tokens)
        lemmatized_tokens = [self.lemmatizer.lemmatize(word, self.get_wordnet_pos(pos)) for word, pos in pos_tags]
        return lemmatized_tokens

    def get_pos_tag(self, sentence):
        tokens = self.remove_punctuation(sentence)
        tokens = word_tokenize(tokens)
        pos_tags = pos_tag(tokens)
        return [pos for _, pos in pos_tags]

    def remove_punctuation(self, sentence):
        return sentence.translate(str.maketrans('', '', string.punctuation))

    def get_wordnet_pos(self, tag):
        if tag.startswith('J'):
            return 'a'
        elif tag.startswith('V'):
            return 'v'
        elif tag.startswith('N'):
            return 'n'
        elif tag.startswith('R'):
            return 'r'
        else:
            return 'n'