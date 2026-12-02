def is_rtf(arg, treat_str_as_data=None):
    """
    Determine if a given input represents an RTF file by checking its magic bytes.

    :param arg: filename, file-like object, or data to check
    :param treat_str_as_data: if True, treat string arguments as data instead of filenames
                              if False, treat string arguments as filenames
                              if None (default), auto-detect based on input type
    :return: True if the input is an RTF file, False otherwise
    """
    # Handle different input types
    try:
        # Determine how to treat string inputs
        if isinstance(arg, str):
            if treat_str_as_data is True:
                # Treat as data - check if it's valid RTF content
                data = arg
            elif treat_str_as_data is False:
                # Treat as filename - handle Unicode paths properly
                with open(arg, 'rb') as f:
                    data = f.read(10)  # Read first 10 bytes to check magic
            else:
                # Auto-detect - treat strings as filenames by default (most common case)
                with open(arg, 'rb') as f:
                    data = f.read(10)  # Read first 10 bytes to check magic
        elif hasattr(arg, 'read'):
            # File-like object - read first few bytes
            original_pos = arg.tell()
            data = arg.read(10)  # Read first 10 bytes to check magic
            arg.seek(original_pos)  # Reset position
        else:
            # Direct data (bytes, bytearray)
            data = arg

        # Ensure data is in bytes format
        if isinstance(data, str):
            # For Python 2 compatibility, convert to bytes
            try:
                data = data.encode('latin1')
            except (UnicodeEncodeError, UnicodeDecodeError):
                # If encoding fails, return False as it's not valid RTF data
                return False

        # Check if the data starts with RTF magic bytes
        # RTF files start with '{\\rtf1'
        return data.startswith(b'{\\rtf1')

    except (IOError, OSError, TypeError, UnicodeError):
        # If we can't read the data or there's an encoding issue, it's not a valid RTF file
        return False
