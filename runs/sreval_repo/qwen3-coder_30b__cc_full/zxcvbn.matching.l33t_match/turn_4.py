def l33t_match(password, _ranked_dictionaries=RANKED_DICTIONARIES,
               _l33t_table=L33T_TABLE):
    matches = []

    # For each possible substring of the password
    for i in range(len(password)):
        for j in range(i, len(password)):
            substring = password[i:j+1]

            # Get the relevant l33t substitutions for this substring
            relevant_table = relevant_l33t_subtable(substring, _l33t_table)

            if not relevant_table:
                continue

            # Generate all possible l33t substitutions for this substring
            l33t_subs = enumerate_l33t_subs(relevant_table)

            # For each dictionary word in the dictionaries, check if it could be 
            # represented by this substring with some l33t substitution
            for dictionary_name, ranked_dict in _ranked_dictionaries.items():
                for word, rank in ranked_dict.items():
                    # Check if this word could be represented by the current substring
                    for sub_dict in l33t_subs:
                        translated = translate(word, sub_dict)
                        if translated == substring.lower():
                            matches.append({
                                'pattern': 'dictionary',
                                'i': i,
                                'j': j,
                                'token': substring,
                                'matched_word': word,
                                'rank': rank,
                                'dictionary_name': dictionary_name,
                                'reversed': False,
                                'l33t': True,
                                'sub': sub_dict
                            })

    # Filter out matches where token length is 1 or less
    matches = [match for match in matches if len(match['token']) > 1]

    return sorted(matches, key=lambda x: (x['i'], x['j']))
