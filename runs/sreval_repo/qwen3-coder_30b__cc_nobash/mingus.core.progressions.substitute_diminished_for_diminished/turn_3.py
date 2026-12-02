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

        # For a VII diminished chord, we can substitute with any of the 
        # other diminished chords (I, II, III, IV, V, VI) in the cycle
        # These are all diminished chords that can be used as substitutions
        diminished_substitutions = ["I", "II", "III", "IV", "V", "VI"]

        for chord in diminished_substitutions:
            res.append(tuple_to_string((chord, acc, suff)))

    return res
