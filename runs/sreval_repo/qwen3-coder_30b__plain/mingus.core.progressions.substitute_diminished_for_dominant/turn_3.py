def substitute_diminished_for_dominant(
    progression, substitute_index, ignore_suffix=False
):
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Diminished progressions - only substitute if it's a diminished chord
    if (
        suff == "dim7"
        or suff == "dim"
        or suff == ""
        and roman in ["VII"]
        or ignore_suffix
        and (suff == "" and roman in ["VII"] or suff in ["dim", "dim7"])
    ):
        if suff == "":
            suff = "dim"

        # Add dominant seventh chord
        last = roman
        for x in range(4):
            next = skip(last, 2)
            dom = skip(last, 5)
            a = interval_diff(last, dom, 8) + acc
            res.append(tuple_to_string((dom, a, "dom7")))
            last = next
    return res
