def l33t_match(password, _ranked_dictionaries=RANKED_DICTIONARIES,
               _l33t_table=L33T_TABLE):
    matches = []

    for sub in enumerate_l33t_subs(
            relevant_l33t_subtable(password, _l33t_table)):
        if not len(sub):
            continue

        subbed_password = translate(password, sub)
        for match in dictionary_match(subbed_password, _ranked_dictionaries):
            token = password[match['i']:match['j'] + 1]
            
            # Check if there's actually a substitution in this token
            # If the original token has characters that were substituted,
            # then it should differ from the matched word
            original_token_lower = token.lower()
            matched_word = match['matched_word']
            
            # If the original token (lowercase) matches the dictionary word exactly,
            # then no substitution occurred in this match
            if original_token_lower == matched_word:
                continue

            # Check that at least one character in the token was actually substituted
            has_substitution = False
            for subbed_chr, chr in sub.items():
                if subbed_chr in token:
                    has_substitution = True
                    break
            
            if not has_substitution:
                continue

            # subset of mappings in sub that are in use for this match
            match_sub = {}
            for subbed_chr, chr in sub.items():
                if subbed_chr in token:
                    match_sub[subbed_chr] = chr
            
            match['l33t'] = True
            match['token'] = token
            match['sub'] = match_sub
            matches.append(match)

    matches = [match for match in matches if len(match['token']) > 1]

    return sorted(matches, key=lambda x: (x['i'], x['j']))
