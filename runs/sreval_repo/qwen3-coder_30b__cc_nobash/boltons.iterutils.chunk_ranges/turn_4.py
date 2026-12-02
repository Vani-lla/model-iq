def chunk_ranges(input_size, chunk_size, input_offset=0, overlap_size=0, align=False):
    """
    Generate ranges that divide an input of a given length into consecutive chunks
    of a specified size.

    Args:
        input_size (int): The total size of the input to be chunked
        chunk_size (int): The size of each chunk
        input_offset (int): The offset from which to start chunking (default: 0)
        overlap_size (int): The amount of overlap between chunks (default: 0)
        align (bool): If True, align chunks to multiples of (chunk_size - overlap_size) (default: False)

    Yields:
        tuple: (start, end) ranges for each chunk

    >>> list(chunk_ranges(10, 3))
    [(0, 3), (3, 6), (6, 9), (9, 10)]
    >>> list(chunk_ranges(10, 3, overlap_size=1))
    [(0, 3), (2, 5), (4, 7), (6, 9), (8, 10)]
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    start = input_offset
    end = start + chunk_size

    while start < input_size:
        # Ensure we don't exceed the input size
        actual_end = min(end, input_size)

        yield (start, actual_end)

        # Move to next chunk
        start = actual_end
        end = start + chunk_size

        # Adjust for overlap (only for subsequent chunks)
        if overlap_size > 0 and start > input_offset:
            start = max(start - overlap_size, input_offset)

        # If align is True, adjust the start position to be aligned
        if align and start < input_size:
            # Calculate step size for alignment
            step = chunk_size - overlap_size
            if step > 0:
                # Align start position to the next multiple of step from input_offset
                offset_from_start = start - input_offset
                remainder = offset_from_start % step
                if remainder != 0:
                    # Move start to the next aligned position
                    start = start + (step - remainder)
                # Ensure we don't go beyond input size
                start = min(start, input_size)

        # If align is True and we're at the last chunk, adjust to fit exactly
        if align and start + chunk_size > input_size:
            end = input_size
