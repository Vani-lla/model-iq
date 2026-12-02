def substitute(progression, substitute_index, depth=0):
    """Generate all possible chord substitutions for a specified chord in a given musical progression.

    This function provides standard harmonic substitutions based on functional harmony principles,
    including common classical and jazz chord replacements. It considers both triad and seventh 
    chord forms depending on the original chord's type or suffix.

    Args:
        progression: List of chord strings (e.g., ['I', 'V7', 'vi'])
        substitute_index: Index of the chord to be substituted
        depth: Recursion depth for nested substitutions (default 0)

    Returns:
        List of all possible standard harmonic substitutions for the specified chord
    """
    if substitute_index < 0 or substitute_index >= len(progression):
        return []

    # Get all possible substitutions from different substitution methods
    all_substitutions = []

    # Add harmonic substitutions (standard functional replacements)
    harmonic_subs = substitute_harmonic(progression, substitute_index, ignore_suffix=True)
    all_substitutions.extend(harmonic_subs)

    # Add minor for major substitutions (functional replacements)
    minor_subs = substitute_minor_for_major(progression, substitute_index, ignore_suffix=True)
    all_substitutions.extend(minor_subs)

    # Add major for minor substitutions (functional replacements)
    major_subs = substitute_major_for_minor(progression, substitute_index, ignore_suffix=True)
    all_substitutions.extend(major_subs)

    # Add diminished for dominant substitutions (functional replacements)
    dom_subs = substitute_diminished_for_dominant(progression, substitute_index, ignore_suffix=True)
    all_substitutions.extend(dom_subs)

    # Remove duplicates and return
    return list(set(all_substitutions))
