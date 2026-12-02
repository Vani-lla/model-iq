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
    
    # If no instrument specified, get all tunings
    if instrument is None:
        for instrument_key in _known.keys():
            result.extend(_known[instrument_key][1].values())
    else:
        # If instrument specified, find matching instruments
        searchi = str.upper(instrument)
        found_instruments = []
        
        # Check for exact match first
        if searchi in _known:
            found_instruments.append(searchi)
        else:
            # Check for prefix matches
            for instrument_key in _known.keys():
                if instrument_key.startswith(searchi):
                    found_instruments.append(instrument_key)
        
        # Add all tunings for matching instruments
        for instrument_key in found_instruments:
            result.extend(_known[instrument_key][1].values())
    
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
