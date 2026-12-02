def substitute_diminished_for_diminished(progression, substitute_index, ignore_suffix=False):
    from mingus.core.progressions import parse_string
    
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Check conditions for substitution
    if ignore_suffix:
        # If ignore_suffix is True, perform substitution regardless of suffix
        if roman in ["VII"]:
            # Substitute VII with III (diminished)
            res.append(tuple_to_string(("III", acc, "dim")))
    else:
        # Only check conditions but do not perform substitution
        if (
            suff == "dim7"
            or suff == "dim"
            or suff == ""
            and roman in ["VII"]
        ):
            # Conditions met but no substitution performed
            pass
    
    return res
