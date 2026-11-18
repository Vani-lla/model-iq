def select_words(s, n):
    vowels = 'aeiou'
    consonants = 'bcdfghjklmnpqrstvwxyz'
    words = s.split()
    result = []
    for word in words:
        count = 0
        for letter in word:
            if letter.lower() in consonants:
                count += 1
        if count == n:
            result.append(word)
    return result

print(select_words('Mary had a little lamb', 4))
print(select_words('Mary had a little lamb', 3))
print(select_words('simple white space', 2))
print(select_words('Hello world', 4))
print(select_words('Uncle sam', 3))