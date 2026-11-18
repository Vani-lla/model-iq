def is_bored(S):
    boredom_count = 0
    sentences = S.split('. ') + S.split('? ') + S.split('! ')  # Split sentences
    for sentence in sentences:
        if sentence.strip().lower().startswith('i '):
            boredom_count += 1
    return boredom_count