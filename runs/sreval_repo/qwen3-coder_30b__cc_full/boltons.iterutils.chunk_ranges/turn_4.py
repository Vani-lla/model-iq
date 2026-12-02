def chunk_ranges(input_size, chunk_size, input_offset=0, overlap_size=0, align=False):
    """
    Generate ranges that divide an input of a given length into consecutive chunks
    of a specified size.

    Args:
        input_size (int): The total size of the input
        chunk_size (int): The size of each chunk
        input_offset (int): The offset to start from (default: 0)
        overlap_size (int): The amount of overlap between chunks (default: 0)
        align (bool): Whether to align chunks to the input size (default: False)

    Yields:
        tuple: (start, end) ranges for each chunk
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if input_offset < 0:
        raise ValueError("input_offset must be non-negative")

    if overlap_size < 0:
        raise ValueError("overlap_size must be non-negative")

    if overlap_size >= chunk_size:
        raise ValueError("overlap_size must be less than chunk_size")

    start = input_offset
    end = start + chunk_size

    # Keep track of the last start position to avoid infinite loops
    last_start = -1

    while start < input_size and start != last_start:
        # Adjust the end position to respect input boundaries
        actual_end = min(end, input_size)

        # If we're aligning and this is the last chunk, adjust it to fit exactly
        if align and actual_end == input_size and (actual_end - start) < chunk_size:
            # Only adjust if we haven't already adjusted this position
            if start != last_start:
                start = actual_end - chunk_size
                end = start + chunk_size
                # Don't yield this adjustment, continue with the new start position
                continue

        yield (start, actual_end)

        # Move to next chunk with overlap
        last_start = start
        start = start + chunk_size - overlap_size
        end = start + chunk_size

        # If we've gone past the input size, break
        if start >= input_size:
            break
