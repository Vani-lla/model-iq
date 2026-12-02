def regex_guesses(match):
    char_class_bases = {
        'alpha_lower': 26,
        'alpha_upper': 26,
        'alpha': 52,
        'alphanumeric': 62,
        'digits': 10,
        'symbols': 33,
    }
    if match['regex_name'] in char_class_bases:
        return char_class_bases[match['regex_name']] ** len(match['token'])
    elif match['regex_name'] == 'recent_year':
        # For recent_year matches, estimate guesses as the difference between
        # the matched year and reference year, with a minimum threshold
        matched_year = int(match['token'])
        diff = abs(matched_year - REFERENCE_YEAR)
        # Apply minimum threshold to avoid too small guess counts
        return max(diff, 10)
    else:
        # For any other regex types, return a simple fallback
        return len(match.get('token', '')) + 1
