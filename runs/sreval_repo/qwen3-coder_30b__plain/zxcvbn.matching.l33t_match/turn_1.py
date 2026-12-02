def l33t_match(password, _ranked_dictionaries=RANKED_DICTIONARIES,
               _l33t_table=L33T_TABLE):
    matches = []
    length = len(password)
    
    # Get the relevant l33t substitutions for this password
    relevant_table = relevant_l33t_subtable(password, _l33t_table)
    
    if not relevant_table:
        return matches
    
    # Generate all possible l33t substitutions
    sub_dicts = enumerate_l33t_subs(relevant_table)
    
    # Try each substitution pattern
    for sub_dict in sub_dicts:
        # Create a translated version of the password
        translated_password = translate(password, sub_dict)
        translated_password_lower = translated_password.lower()
        
        # Look for dictionary matches in the translated password
        for dictionary_name, ranked_dict in _ranked_dictionaries.items():
            for i in range(length):
                for j in range(i, length):
                    if translated_password_lower[i:j + 1] in ranked_dict:
                        word = translated_password_lower[i:j + 1]
                        rank = ranked_dict[word]
                        
                        # Create match with original password indices
                        matches.append({
                            'pattern': 'dictionary',
                            'i': i,
                            'j': j,
                            'token': password[i:j + 1],
                            'matched_word': word,
                            'rank': rank,
                            'dictionary_name': dictionary_name,
                            'reversed': False,
                            'l33t': True,
                            'substitution_table': sub_dict
                        })
    
    return sorted(matches, key=lambda x: (x['i'], x['j']))
