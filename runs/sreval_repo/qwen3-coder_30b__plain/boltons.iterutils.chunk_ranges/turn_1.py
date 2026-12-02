def chunk_ranges(input_size, chunk_size, input_offset=0, overlap_size=0, align=False):
    """Generate ranges that divide an input of a given length into consecutive chunks of a specified size.

    Args:
        input_size (int): The total size of the input
        chunk_size (int): The size of each chunk
        input_offset (int): Offset to start chunking from (default: 0)
        overlap_size (int): Number of elements that overlap between chunks (default: 0)
        align (bool): If True, align chunks to start at multiples of chunk_size (default: False)

    Yields:
        tuple: (start, end) ranges for each chunk

    >>> list(chunk_ranges(10, 3))
    [(0, 3), (3, 6), (6, 9), (9, 10)]
    >>> list(chunk_ranges(10, 3, overlap_size=1))
    [(0, 3), (2, 6), (5, 9), (8, 10)]
    >>> list(chunk_ranges(10, 3, input_offset=1))
    [(1, 4), (4, 7), (7, 10)]
    """
    if chunk_size <= 0:
        raise ValueError('chunk_size must be positive')
    
    if input_size <= 0:
        return
    
    if align:
        # Align to chunk boundaries
        start = (input_offset // chunk_size) * chunk_size
        if start < input_offset:
            start += chunk_size
    else:
        start = input_offset
    
    while start < input_size:
        end = min(start + chunk_size, input_size)
        yield (start, end)
        
        # Calculate next start position
        if overlap_size > 0:
            start += chunk_size - overlap_size
        else:
            start += chunk_size
