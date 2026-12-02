def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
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

        # Generate sequence of four chords by iteratively skipping
        last = roman
        for x in range(4):
            next_chord = skip(last, 2)  # Skip by 2 steps (major second)
            dom = skip(last, 5)         # Skip by 5 steps (perfect fifth) to get dominant
            a = interval_diff(last, dom, 8) + acc  # Calculate accidentals for dominant
            res.append(tuple_to_string((dom, a, "dom7")))
            last = next_chord
    return res
