def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute a diminished chord for a dominant chord in a chord progression at a specified index.

    'dim' and 'dim7' suffixes recognized, and 'VI' if there is no suffix.

    Example:
    >>> substitute_diminished_for_dominant(['VII'], 0)
    ['V']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished to dominant substitution
    if (
        suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
        or ignore_suffix
    ):
        # Find the dominant chord that corresponds to the diminished chord
        if roman == "VII" or suff == "dim" or suff == "dim7":
            # VII dim can be substituted with V (dominant)
            res.append(tuple_to_string(("V", acc, "")))
            
            # Also handle the case where we want to keep the suffix
            if suff == "dim7":
                res.append(tuple_to_string(("V", acc, "7")))
            elif suff == "dim":
                res.append(tuple_to_string(("V", acc, "")))
    
    return res
