def is_rtf(arg, treat_str_as_data=False):
    RTF_MAGIC = b'{\\rtf1'
    magic_len = len(RTF_MAGIC)
    
    # Handle bytes input
    if isinstance(arg, bytes):
        return arg[:magic_len] == RTF_MAGIC
    
    # Handle bytearray input
    if isinstance(arg, bytearray):
        return arg[:magic_len] == RTF_MAGIC
    
    # Handle string input
    if isinstance(arg, str):
        if treat_str_as_data:
            # If treating string as data, convert to bytes
            return arg.encode('utf-8')[:magic_len] == RTF_MAGIC
        else:
            # If string is a file path, try to open and read
            try:
                with open(arg, 'rb') as f:
                    return f.read(magic_len) == RTF_MAGIC
            except (IOError, OSError):
                return False
    
    # Handle file-like objects
    if hasattr(arg, 'read') and hasattr(arg, 'seek'):
        try:
            # Save current position
            original_pos = arg.tell()
            # Read magic bytes
            magic_bytes = arg.read(magic_len)
            # Restore position
            arg.seek(original_pos)
            return magic_bytes == RTF_MAGIC
        except (IOError, OSError):
            return False
    
    # Handle iterable inputs (list, tuple, etc.)
    if hasattr(arg, '__iter__') and not isinstance(arg, (str, bytes, bytearray)):
        try:
            # Try to get first few elements
            iter_arg = iter(arg)
            magic_bytes = b''.join(next(iter_arg) for _ in range(magic_len))
            return magic_bytes == RTF_MAGIC
        except (StopIteration, TypeError):
            return False
    
    return False
