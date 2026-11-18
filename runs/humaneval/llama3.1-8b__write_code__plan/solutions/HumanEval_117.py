import re

def select_words(s, n):
    def count_consonants(word):
        return sum(1 for char in word if re.match('[bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ]', char))

    words = s.split()
    result = [word for word in words if count_consonants(word) == n]
    return result

# Test the function
print(select_words("Mary had a little lamb", 4))  # ==> ['little']
print(select_words("Mary had a little lamb", 3))  # ==> ['Mary', 'lamb']
print(select_words("simple white space", 2))  # ==> []
print(select_words("Hello world", 4))  # ==> ['world']
print(select_words("Uncle sam", 3))  # ==> ['Uncle']