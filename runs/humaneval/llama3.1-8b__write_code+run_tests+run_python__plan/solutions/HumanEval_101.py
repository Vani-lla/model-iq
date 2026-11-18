def words_string(s):
    return [word for sub in s.split(',') for word in sub.split()]