def substitute(progression, substitute_index, depth=0):
    """
    Do standard harmonic substitutions based on classical harmonic conventions.
    
    Only includes substitutions that are based on standard harmonic conventions,
    such as common classical or functional chord replacements.
    
    Examples:
    >>> substitute(['I'], 0)
    ['III', 'VI']
    >>> substitute(['V'], 0)
    ['VII', 'VIIdim7', 'IIdim7', 'IVdim7', 'bVIIdim7']
    """
    res = []
    simple_substitutions = [
        ("I", "III"),
        ("I", "VI"),
        ("IV", "II"),
        ("IV", "VI"),
        ("V", "VII"),
        ("V", "VIIdim7"),
        ("V", "IIdim7"),
        ("V", "IVdim7"),
        ("V", "bVIIdim7"),
    ]
    p = progression[substitute_index]
    (roman, acc, suff) = parse_string(p)

    # Do the simple harmonic substitutions
    if suff == "" or suff == "7":
        for subs in simple_substitutions:
            r = None
            if roman == subs[0]:
                r = subs[1]
            elif roman == subs[1]:
                r = subs[0]
            if r != None:
                res.append(tuple_to_string((r, acc, "")))

                # Add seventh or triad depending on r
                if r[-1] != "7":
                    res.append(tuple_to_string((r, acc, "7")))
                else:
                    res.append(tuple_to_string((r[:-1], acc, "")))

    # Minor to major substitution (standard classical)
    if suff == "m" or suff == "m7":
        n = skip(roman, 2)
        a = interval_diff(roman, n, 3) + acc
        res.append(tuple_to_string((n, a, "M")))
        res.append(tuple_to_string((n, a, "M7")))

    # Major to minor substitution (standard classical)
    if suff == "M" or suff == "M7":
        n = skip(roman, 5)
        a = interval_diff(roman, n, 9) + acc
        res.append(tuple_to_string((n, a, "m")))
        res.append(tuple_to_string((n, a, "m7")))

    # Diminished chord substitutions (standard classical)
    if suff == "dim7" or suff == "dim":
        # Add the corresponding dominant seventh
        res.append(tuple_to_string((skip(roman, 5), acc, "dom7")))

        # Add diminished chord
        last = roman
        for x in range(3):
            next = skip(last, 2)
            acc += interval_diff(last, next, 3)
            res.append(tuple_to_string((next, acc, suff)))
            last = next
    
    # Handle recursive substitutions with depth limit
    res2 = []
    if depth > 0:
        for x in res:
            new_progr = progression[:]
            new_progr[substitute_index] = x
            res2 += substitute(new_progr, substitute_index, depth - 1)
    
    return res + res2
