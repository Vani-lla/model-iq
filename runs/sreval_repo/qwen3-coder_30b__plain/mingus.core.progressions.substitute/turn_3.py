def substitute(progression, substitute_index, depth=0):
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
                # Determine the appropriate suffix based on original chord type
                if suff == "":
                    # Original was a triad, keep it as triad
                    res.append(tuple_to_string((r, acc, "")))
                elif suff == "7":
                    # Original was a seventh, keep it as seventh
                    res.append(tuple_to_string((r, acc, "7")))
    
    return res
