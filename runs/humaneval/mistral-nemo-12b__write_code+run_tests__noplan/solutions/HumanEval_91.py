def is_bored(S):
    boredom_count = 0
    sentences = S.split('.')
    for sentence in sentences:
        if sentence.startswith('I'):
            boredom_count += 1
    return boredom_count
