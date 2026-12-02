def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute a diminished chord for a dominant chord.

    'dim' and 'dim7' suffixes recognized, and 'VII' if there is no suffix.

    Example:
    >>> substitute_diminished_for_dominant(['VII'], 0)
    ['IIdom7', 'bIVdom7', 'bbVIdom7']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished progressions
    if (
        suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
        or ignore_suffix
    ):
        if suff == "":
            suff = "dim"

        # Add the corresponding dominant seventh
        res.append(tuple_to_string((skip(roman, 5), acc, "dom7")))

        n = skip(roman, 1)
        res.append(tuple_to_string((n, acc + interval_diff(roman, n, 1), "dom7")))
    return res
