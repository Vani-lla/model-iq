def is_bored(S):
    boredom_count = 0
    sentences = S.split('. ') if S.endswith('.') else S.split('! ') if S.endswith('! ') else S.split('? ') 
    for sentence in sentences:
        if sentence.strip().startswith('I'):
            boredom_count += 1
    return boredom_count