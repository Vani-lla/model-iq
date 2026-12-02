def substitute_diminished_for_diminished(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute diminished chords for other diminished chords.

    Examples:
    >>> substitute_diminished_for_diminished(['VII'], 0)
    ['I', 'II', 'III', 'IV', 'V', 'VI']
    >>> substitute_diminished_for_diminished(['VIIdim7'], 0)
    ['Idim7', 'IIdim7', 'IIIdim7', 'IVdim7', 'Vdim7', 'VIdim7']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished progressions - if ignore_suffix is True, we perform substitution regardless
    if ignore_suffix or (
        suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
    ):
        if suff == "":
            suff = "dim"

        # Add all possible diminished chords that could replace this one
        # In a cycle of 6 diminished chords (since there are 7 notes but we're 
        # looking at the diminished chord pattern)
        last = roman
        for x in range(6):  # 6 diminished chords in a cycle
            next = skip(last, 2)
            a = interval_diff(last, next, 3) + acc
            # For the basic case (no suffix), return just the roman numeral
            # For dim7 or dim suffixes, include the suffix
            if suff == "dim":
                res.append(tuple_to_string((next, a, "")))
            else:
                res.append(tuple_to_string((next, a, suff)))
            last = next
    return res
