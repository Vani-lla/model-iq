def substitute_diminished_for_diminished(
    progression, substitute_index, ignore_suffix=False
):
    """Substitute a diminished chord for another diminished chord in a given chord progression at a specified index.

    Examples:
    >>> substitute_diminished_for_diminished(['IIdim7'], 0)
    ['IIIdim7']
    >>> substitute_diminished_for_diminished(['IIIdim7'], 0)
    ['IVdim7']
    """
    (roman, acc, suff) = parse_string(progression[substitute_index])
    res = []

    # Check if the chord is diminished
    if (
        suff == "dim"
        or suff == "dim7"
        or suff == "m7b5"
        or suff == ""
        and roman in ["I", "IV", "V"]
        or ignore_suffix
    ):
        # For diminished chords, we can substitute with other diminished chords
        # The pattern is to move by a perfect fourth (5 semitones) 
        # or by a perfect fifth (7 semitones) depending on the context
        
        # Simple substitution: move up by 5 semitones (perfect fourth)
        if roman == "I":
            n = "IV"
        elif roman == "IV":
            n = "VII"
        elif roman == "V":
            n = "II"
        else:
            # For other cases, we'll use a simple pattern
            # This is a simplified approach - in reality, diminished chords 
            # can be substituted in various ways depending on context
            n = skip(roman, 5)  # Move by perfect fourth
        
        a = acc  # Keep the same accidentals
        
        # Determine suffix for the new chord
        if suff == "dim" or ignore_suffix:
            res.append(tuple_to_string((n, a, "dim")))
        elif suff == "dim7" or ignore_suffix:
            res.append(tuple_to_string((n, a, "dim7")))
        elif suff == "m7b5" or ignore_suffix:
            res.append(tuple_to_string((n, a, "m7b5")))
        elif suff == "" or ignore_suffix:
            # For no suffix, we'll use the diminished form
            res.append(tuple_to_string((n, a, "dim")))
    
    return res


def skip(roman_numeral, intervals):
    """Helper function to get the next roman numeral after skipping a certain number of intervals."""
    try:
        index = numerals.index(roman_numeral)
        new_index = (index + intervals) % 7
        return numerals[new_index]
    except ValueError:
        return roman_numeral


def interval_diff(from_roman, to_roman, expected_interval):
    """Helper function to calculate the interval difference."""
    try:
        from_index = numerals.index(from_roman)
        to_index = numerals.index(to_roman)
        diff = (to_index - from_index) % 7
        return diff
    except ValueError:
        return 0
