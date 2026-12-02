def chunk_ranges(input_size, chunk_size, input_offset=0, overlap_size=0, align=False):
    """
    Generate chunk ranges with optional overlap.
    
    Args:
        input_size (int): Size of the input to be chunked
        chunk_size (int): Size of each chunk
        input_offset (int): Offset from the start of the input (default: 0)
        overlap_size (int): Number of elements that consecutive chunks should overlap (default: 0)
        align (bool): Whether to align chunks to input boundaries (default: False)
    
    Yields:
        tuple: (start, end) ranges for each chunk
    
    Example:
        >>> list(chunk_ranges(10, 3, overlap_size=1))
        [(0, 3), (2, 6), (5, 9), (8, 10)]
    """
    input_size = _validate_positive_int(input_size, 'input_size', strictly_positive=False)
    chunk_size = _validate_positive_int(chunk_size, 'chunk_size')
    input_offset = _validate_positive_int(input_offset, 'input_offset', strictly_positive=False)
    overlap_size = _validate_positive_int(overlap_size, 'overlap_size', strictly_positive=False)

    # Handle the case where input_size is 0
    if input_size == 0:
        return
    
    # Calculate the actual start and end positions based on offset
    actual_start = input_offset
    actual_end = input_size + input_offset
    
    # If overlap is specified, we need to adjust the chunking logic
    if overlap_size > 0:
        # With overlap, we generate chunks that may overlap
        current_start = actual_start
        while current_start < actual_end:
            current_end_chunk = min(current_start + chunk_size, actual_end)
            yield (current_start, current_end_chunk)
            # Calculate next start position with overlap
            current_start = current_end_chunk - overlap_size
    else:
        # Basic chunking without overlap
        current_start = actual_start
        while current_start < actual_end:
            current_end_chunk = min(current_start + chunk_size, actual_end)
            yield (current_start, current_end_chunk)
            current_start = current_end_chunk
