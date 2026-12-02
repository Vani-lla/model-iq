def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute a dominant chord for a diminished chord.

    '7' and 'dom7' suffixes recognized, and 'V' if there is no suffix.

    Example:
    >>> substitute_diminished_for_dominant(['V'], 0)
    ['IIdim7', 'bIVdim7', 'bbVIdim7', 'IIIIdim7']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Dominant progressions - only substitute if it's a dominant chord
    if (
        suff == "dom7"
        or suff == "7"
        or suff == ""
        and roman in ["V"]
        or ignore_suffix
    ):
        if suff == "":
            suff = "7"

        # Add the corresponding diminished seventh chords
        last = roman
        for x in range(4):
            next = skip(last, 2)
            acc += interval_diff(last, next, 3)
            res.append(tuple_to_string((next, acc, "dim7")))
            last = next
    return res
