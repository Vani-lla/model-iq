def substitute_diminished_for_diminished(progression, substitute_index):
    from mingus.core.progressions import parse_string, skip, interval_diff, tuple_to_string
    
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished progressions - only process dim, dim7, or empty suffix with VII
    if (
        suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
    ):
        if suff == "":
            suff = "dim"

        # Add diminished chord
        last = roman
        for x in range(3):
            next = skip(last, 2)
            acc += interval_diff(last, next, 3)
            res.append(tuple_to_string((next, acc, suff)))
            last = next
    return res
