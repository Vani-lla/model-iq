def is_bored(S):
    sentences = S.split('. ') + S.split('? ') + S.split('! ')
    boredom_count = 0
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence.startswith('I '):
            boredom_count += 1
    return boredom_count
