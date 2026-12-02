def substitute_diminished_for_diminished(
    progression, substitute_index, ignore_suffix=False
):
    from mingus.core.progressions import parse_string, skip, interval_diff, tuple_to_string
    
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

        # Add diminished chord
        last = roman
        for x in range(3):
            next = skip(last, 2)
            acc += interval_diff(last, next, 3)
            res.append(tuple_to_string((next, acc, suff)))
            last = next
    return res
