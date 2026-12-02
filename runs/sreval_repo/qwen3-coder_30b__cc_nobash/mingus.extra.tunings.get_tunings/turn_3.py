def get_tunings(instrument=None, nr_of_strings=None, nr_of_courses=None):
    """Return a list of all available tunings, optionally filtered by instrument and other criteria.

    Args:
        instrument: Filter by instrument name (case-insensitive prefix match)
        nr_of_strings: Filter by number of strings
        nr_of_courses: Filter by number of courses

    Returns:
        List of StringTuning objects
    """
    result = []

    # If no instrument specified, return all tunings
    if instrument is None:
        for instrument_name in _known:
            for description in _known[instrument_name][1]:
                tuning = _known[instrument_name][1][description]
                # Apply filters
                if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                    continue
                if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                    continue
                result.append(tuning)
    else:
        # Filter by instrument
        searchi = str.upper(instrument)
        keys = list(_known.keys())
        for x in keys:
            if (
                searchi not in keys
                and x.find(searchi) == 0
                or searchi in keys
                and x == searchi
            ):
                for description in _known[x][1]:
                    tuning = _known[x][1][description]
                    # Apply filters
                    if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                        continue
                    if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                        continue
                    result.append(tuning)

    return result
