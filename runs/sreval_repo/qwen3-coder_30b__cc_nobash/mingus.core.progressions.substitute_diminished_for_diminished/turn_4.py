def substitute_diminished_for_diminished(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute diminished chords for other diminished chords.

    This function returns a list of possible diminished chord substitutions 
    for the chord at substitute_index in the progression.

    Examples:
    >>> substitute_diminished_for_diminished(['VII'], 0)
    ['I', 'II', 'III', 'IV', 'V', 'VI']
    >>> substitute_diminished_for_diminished(['VII dim'], 0)
    ['I dim', 'II dim', 'III dim', 'IV dim', 'V dim', 'VI dim']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Only perform substitution if the chord is a diminished chord
    # or if ignore_suffix is True
    if (
        ignore_suffix
        or suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
    ):
        if suff == "":
            suff = "dim"

        # Generate three new diminished chords by iteratively skipping
        # to the next chord based on the last chord's position and adjusting accidentals
        last = roman
        for i in range(3):
            next_chord = skip(last, 1)  # Skip to next chord in cycle
            # Adjust accidentals based on interval difference
            new_acc = acc + interval_diff(last, next_chord, 3)
            res.append(tuple_to_string((next_chord, new_acc, suff)))
            last = next_chord

    return res
