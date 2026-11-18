def is_bored(S):
    sentences = S.split('. ') + S.split('? ') + S.split('! ')
    boredom_count = 0
    for sentence in sentences:
        if sentence.strip().startswith('I '):
            boredom_count += 1
    return boredom_count
