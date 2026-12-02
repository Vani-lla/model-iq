def estimate_guesses(match, password):
    # if guesses are already calculated for this match (cached), return them
    if 'guesses' in match and match['guesses'] is not None:
        return Decimal(match['guesses'])

    # calculate guesses based on pattern type
    if match.get('pattern') == 'bruteforce':
        guesses = bruteforce_guesses(match)
    elif match.get('pattern') == 'dictionary':
        guesses = dictionary_guesses(match)
    elif match.get('pattern') == 'repeat':
        guesses = repeat_guesses(match)
    elif match.get('pattern') == 'sequence':
        guesses = sequence_guesses(match)
    elif match.get('pattern') == 'regex':
        guesses = regex_guesses(match)
    elif match.get('pattern') == 'date':
        guesses = date_guesses(match)
    elif match.get('pattern') == 'spatial':
        guesses = spatial_guesses(match)
    else:
        # fallback for unknown patterns or when pattern is not specified
        return Decimal(1)

    return Decimal(guesses)
