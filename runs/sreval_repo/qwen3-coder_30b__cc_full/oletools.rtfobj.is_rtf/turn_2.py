def is_rtf(arg, treat_str_as_data=False):
    """
    Determine if a given input represents an RTF file by checking its magic bytes.

    :param arg: filename, file-like object, or data to check
    :param treat_str_as_data: if True, treat string arguments as data instead of filenames
    :return: True if the input is an RTF file, False otherwise
    """
    # Handle different input types
    try:
        if treat_str_as_data or not isinstance(arg, str):
            # If it's not a string or treat_str_as_data is True, treat as data
            if hasattr(arg, 'read'):
                # File-like object - read first few bytes
                original_pos = arg.tell()
                data = arg.read(10)  # Read first 10 bytes to check magic
                arg.seek(original_pos)  # Reset position
            else:
                # Direct data (bytes, bytearray, or string)
                data = arg
        else:
            # Treat as filename - open and read first few bytes
            with open(arg, 'rb') as f:
                data = f.read(10)  # Read first 10 bytes to check magic

        # Ensure data is in bytes format
        if isinstance(data, str):
            # For Python 2 compatibility, convert to bytes
            try:
                data = data.encode('latin1')
            except UnicodeEncodeError:
                # If encoding fails, try utf-8
                data = data.encode('utf-8')

        # Check if the data starts with RTF magic bytes
        # RTF files start with '{\\rtf1'
        return data.startswith(b'{\\rtf1')

    except (IOError, OSError, TypeError):
        # If we can't read the data, it's not a valid RTF file
        return False
