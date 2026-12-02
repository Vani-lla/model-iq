def l33t_match(password, _ranked_dictionaries=RANKED_DICTIONARIES,
               _l33t_table=L33T_TABLE):
    matches = []
    length = len(password)
    password_lower = password.lower()

    # Find which l33t characters are actually in the password
    relevant_subtable = relevant_l33t_subtable(password_lower, _l33t_table)

    if not relevant_subtable:
        return matches

    # Generate all possible l33t substitutions for the password
    l33t_subs = enumerate_l33t_subs(relevant_subtable)

    # For each possible substitution, check if it forms a dictionary word
    for i in range(length):
        for j in range(i, length):
            substring = password_lower[i:j + 1]

            # Try each l33t substitution to see if it matches a dictionary word
            for sub_dict in l33t_subs:
                translated = translate(substring, sub_dict)

                # Check if the translated version is in any dictionary and 
                # if there was actually a substitution (not just a direct match)
                if translated != substring:  # Only proceed if there was an actual substitution
                    for dictionary_name, ranked_dict in _ranked_dictionaries.items():
                        if translated in ranked_dict:
                            rank = ranked_dict[translated]
                            matches.append({
                                'pattern': 'dictionary',
                                'i': i,
                                'j': j,
                                'token': password[i:j + 1],
                                'matched_word': translated,
                                'rank': rank,
                                'dictionary_name': dictionary_name,
                                'reversed': False,
                                'l33t': True,
                                'sub': sub_dict
                            })
                            break  # Found a match, no need to check other dictionaries

    return sorted(matches, key=lambda x: (x['i'], x['j']))
