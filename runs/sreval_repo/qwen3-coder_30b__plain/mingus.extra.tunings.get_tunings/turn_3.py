def get_tunings(instrument=None, nr_of_strings=None, nr_of_courses=None):
    """Get all tunings that satisfy the constraints.
    
    Args:
        instrument: (optional) String to match instrument name (case-insensitive prefix)
        nr_of_strings: (optional) Exact number of strings to filter by
        nr_of_courses: (optional) Exact number of courses to filter by
    
    Returns:
        List of StringTuning objects that match the criteria
    """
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
            match = True
            
            # Check string count if specified
            if nr_of_strings is not None and tuning.count_strings() != nr_of_strings:
                match = False
                
            # Check course count if specified  
            if nr_of_courses is not None and tuning.count_courses() != nr_of_courses:
                match = False
                
            if match:
                filtered_result.append(tuning)
                
        result = filtered_result
    
    return result
