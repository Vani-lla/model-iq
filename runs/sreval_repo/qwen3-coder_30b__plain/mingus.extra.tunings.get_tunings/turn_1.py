def get_tunings(instrument=None, nr_of_strings=None, nr_of_courses=None):
    """Return a list of all available tunings.

    If instrument is specified, only return tunings for that instrument.
    If nr_of_strings is specified, only return tunings with that number of strings.
    If nr_of_courses is specified, only return tunings with that number of courses.

    Example:
    >>> get_tunings()
    [<StringTuning instance at 0x139ac20>, <StringTuning instance at 0x139ac50>, ...]
    >>> get_tunings('guitar')
    [<StringTuning instance at 0x139ac20>, <StringTuning instance at 0x139ac50>]
    """
    result = []
    
    # If no instrument specified, return all tunings
    if instrument is None:
        for instrument_name in _known:
            for tuning in _known[instrument_name][1].values():
                if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                    continue
                if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                    continue
                result.append(tuning)
    else:
        # If instrument specified, return tunings for that instrument
        searchi = str.upper(instrument)
        keys = list(_known.keys())
        for x in keys:
            if (
                searchi not in keys
                and x.find(searchi) == 0
                or searchi in keys
                and x == searchi
            ):
                for tuning in _known[x][1].values():
                    if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                        continue
                    if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                        continue
                    result.append(tuning)
    
    return result
