def substitute(progression, substitute_index, depth=0):
    """Generate all possible chord substitutions for a specified chord in a given musical progression.

    This function provides standard harmonic substitutions based on classical music theory:
    - I can be substituted with III or VI (both triads and sevenths)
    - IV can be substituted with II or VI (both triads and sevenths) 
    - V can be substituted with VII (both triad and seventh)
    - Minor chords can be substituted with their major equivalents
    - Major chords can be substituted with their minor equivalents

    Args:
        progression: List of chord strings (e.g., ['I', 'V7'])
        substitute_index: Index of the chord to substitute
        depth: Recursion depth for nested substitutions (default 0)

    Returns:
        List of possible standard harmonic substitutions for the specified chord
    """
    if substitute_index < 0 or substitute_index >= len(progression):
        return []

    res = []
    p = progression[substitute_index]
    (roman, acc, suff) = parse_string(p)

    # Standard harmonic substitutions - maintain the original chord form (triad vs seventh)
    if suff == "" or suff == "7":
        # I can be substituted with III or VI
        if roman == "I":
            res.append(tuple_to_string(("III", acc, "")))
            res.append(tuple_to_string(("VI", acc, "")))
            res.append(tuple_to_string(("III", acc, "7")))
            res.append(tuple_to_string(("VI", acc, "7")))
        # IV can be substituted with II or VI
        elif roman == "IV":
            res.append(tuple_to_string(("II", acc, "")))
            res.append(tuple_to_string(("VI", acc, "")))
            res.append(tuple_to_string(("II", acc, "7")))
            res.append(tuple_to_string(("VI", acc, "7")))
        # V can be substituted with VII
        elif roman == "V":
            res.append(tuple_to_string(("VII", acc, "")))
            res.append(tuple_to_string(("VII", acc, "7")))

    # Minor to major substitutions - maintain the original chord form (triad vs seventh)
    if suff == "m" or suff == "m7":
        n = skip(roman, 2)
        a = interval_diff(roman, n, 3) + acc
        res.append(tuple_to_string((n, a, "M")))
        res.append(tuple_to_string((n, a, "M7")))

    # Major to minor substitutions - maintain the original chord form (triad vs seventh)
    if suff == "M" or suff == "M7":
        n = skip(roman, 5)
        a = interval_diff(roman, n, 9) + acc
        res.append(tuple_to_string((n, a, "m")))
        res.append(tuple_to_string((n, a, "m7")))

    # Apply recursive substitutions if depth > 0
    if depth > 0:
        # Create a copy of the result list to avoid modifying during iteration
        result_copy = res[:]
        for substitution in result_copy:
            # Parse the substitution to see what we're working with
            (sub_roman, sub_acc, sub_suff) = parse_string(substitution)

            # Only recursively substitute if it's a chord that can be further substituted
            # This prevents infinite recursion by limiting which chords get recursively substituted
            if sub_roman in ["I", "IV", "V"] or sub_suff == "m" or sub_suff == "M":
                # Create a new progression with this substitution
                new_progression = progression[:]
                new_progression[substitute_index] = substitution

                # Get substitutions for this new chord
                sub_results = substitute(new_progression, substitute_index, depth - 1)

                # Add the recursive results to our main result
                res.extend(sub_results)

    # Remove duplicates and return
    return list(set(res))
