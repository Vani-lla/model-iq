def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute a diminished chord for a dominant chord.

    'dim' and 'dim7' suffixes recognized, and 'VII' if there is no suffix.

    Example:
    >>> substitute_diminished_for_dominant(['VII'], 0)
    ['IIdom7']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished progressions
    if (
        suff.strip() == "dim7"
        or suff.strip() == "dim"
        or suff.strip() == ""
        and roman in ["VII"]
        or ignore_suffix
    ):
        if suff.strip() == "":
            suff = "dim"

        # Add dominant seventh chord (the dominant of the diminished chord)
        # For VII dim, the dominant is II dom7
        n = skip(roman, 2)  # Move up 2 steps to get the dominant
        a = interval_diff(roman, n, 3) + acc  # Adjust for accidentals
        res.append(tuple_to_string((n, a, "dom7")))
    return res
