def get_tunings(instrument=None, nr_of_strings=None, nr_of_courses=None):
    result = []
    keys = list(_known.keys())
    for x in keys:
        # If instrument is specified, check if it matches case-insensitively
        if instrument is not None:
            if str.upper(instrument) not in keys and x.find(str.upper(instrument)) == 0:
                # Match found - add all tunings for this instrument
                result += list(_known[x][1].values())
            elif str.upper(instrument) in keys and x == str.upper(instrument):
                # Exact match found - add all tunings for this instrument
                result += list(_known[x][1].values())
        else:
            # No instrument specified, add all tunings
            result += list(_known[x][1].values())
    
    # Apply string/course filtering if specified
    if nr_of_strings is not None or nr_of_courses is not None:
        filtered_result = []
        for tuning in result:
            if nr_of_strings is not None and nr_of_courses is None:
                if tuning.count_strings() == nr_of_strings:
                    filtered_result.append(tuning)
            elif nr_of_strings is None and nr_of_courses is not None:
                if tuning.count_courses() == nr_of_courses:
                    filtered_result.append(tuning)
            elif nr_of_strings is not None and nr_of_courses is not None:
                if (tuning.count_courses() == nr_of_courses and 
                    tuning.count_strings() == nr_of_strings):
                    filtered_result.append(tuning)
            else:
                # No filtering needed
                filtered_result.append(tuning)
        result = filtered_result
    
    return result
