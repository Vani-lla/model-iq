def chunk_ranges(input_size, chunk_size, input_offset=0, overlap_size=0, align=False):
    input_size = _validate_positive_int(input_size, 'input_size', strictly_positive=False)
    chunk_size = _validate_positive_int(chunk_size, 'chunk_size')
    input_offset = _validate_positive_int(input_offset, 'input_offset', strictly_positive=False)
    overlap_size = _validate_positive_int(overlap_size, 'overlap_size', strictly_positive=False)

    input_stop = input_offset + input_size
    
    # Calculate the step size
    step_size = chunk_size - overlap_size
    
    if align:
        # Align the starting position to a multiple of step_size
        aligned_start = ((input_offset // step_size) * step_size)
        # If the offset is not already aligned, adjust it
        if input_offset % step_size != 0:
            aligned_start += step_size
    else:
        aligned_start = input_offset
    
    for i in range(aligned_start, input_stop, step_size):
        yield (i, min(i + chunk_size, input_stop))

        if i + chunk_size >= input_stop:
            return
