def get_tunings(instrument=None, nr_of_strings=None, nr_of_courses=None):
    """Return a list of all available tunings, optionally filtered by instrument and/or number of strings/courses.

    If no arguments are provided, return all tunings.
    If instrument is provided, return tunings for that instrument (case-insensitive prefix matching).
    If nr_of_strings is provided, filter by number of strings.
    If nr_of_courses is provided, filter by number of courses.
    """
    result = []

    # If no instrument specified, get all tunings
    if instrument is None:
        for inst_name in _known:
            instrument_dict = _known[inst_name][1]
            for desc_name in instrument_dict:
                tuning = instrument_dict[desc_name]
                # Apply string/course filtering if specified
                if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                    continue
                if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                    continue
                result.append(tuning)
    else:
        # Specific instrument requested - use case-insensitive prefix matching
        searchi = str.upper(instrument)
        keys = list(_known.keys())
        for x in keys:
            if (
                searchi not in keys
                and x.find(searchi) == 0
                or searchi in keys
                and x == searchi
            ):
                instrument_dict = _known[x][1]
                for desc_name in instrument_dict:
                    tuning = instrument_dict[desc_name]
                    # Apply string/course filtering if specified
                    if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                        continue
                    if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                        continue
                    result.append(tuning)

    return result
