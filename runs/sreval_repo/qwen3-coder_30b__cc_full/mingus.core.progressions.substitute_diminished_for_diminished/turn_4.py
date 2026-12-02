def substitute_diminished_for_diminished(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute diminished chords for other diminished chords.

    Examples:
    >>> substitute_diminished_for_diminished(['VII'], 0)
    ['I', 'II', 'III']
    >>> substitute_diminished_for_diminished(['VIIdim7'], 0)
    ['Idim7', 'IIdim7', 'IIIdim7']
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

        # Generate three new diminished chords by iteratively skipping to the next chord
        # based on the last chord's position and adjusting accidentals
        last = roman
        for x in range(3):  # Generate exactly 3 diminished chords
            next = skip(last, 2)  # Skip by 2 positions (as in diminished chord cycle)
            a = interval_diff(last, next, 3) + acc  # Calculate proper accidental adjustment
            # For the basic case (no suffix), return just the roman numeral
            # For dim7 or dim suffixes, include the suffix
            if suff == "dim":
                res.append(tuple_to_string((next, a, "")))
            else:
                res.append(tuple_to_string((next, a, suff)))
            last = next
    return res
